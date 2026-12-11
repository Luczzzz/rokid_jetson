# Camera capture module for Rokid Glass3
# Captures video stream and sends frames to Jetson for processing

import cv2
import socket
import struct
import pickle
import threading
import logging
from typing import Optional

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class VideoCapturer:
    """视频采集器 - 从 Rokid Glass3 摄像头捕获视频流"""
    
    def __init__(self, resolution: tuple = (1280, 720), fps: int = 30):
        self.resolution = resolution
        self.fps = fps
        self.cap: Optional[cv2.VideoCapture] = None
        self.is_running = False
        self.frame_buffer = None
        
    def start(self) -> bool:
        """启动视频采集"""
        try:
            # Rokid Glass3 摄像头初始化
            # 可能需要通过 Rokid SDK 或 Android ADB 获取摄像头权限
            self.cap = cv2.VideoCapture(0)  # 默认摄像头，实际使用时替换为 Glass3 SDK
            
            if not self.cap.isOpened():
                logger.error("无法打开摄像头")
                return False
                
            self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, self.resolution[0])
            self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self.resolution[1])
            self.cap.set(cv2.CAP_PROP_FPS, self.fps)
            
            self.is_running = True
            logger.info(f"视频采集已启动: {self.resolution[0]}x{self.resolution[1]} @ {self.fps}fps")
            return True
            
        except Exception as e:
            logger.error(f"启动视频采集失败: {e}")
            return False
    
    def read(self) -> Optional[bytes]:
        """读取一帧图像（JPEG 编码）"""
        if not self.is_running or self.cap is None:
            return None
            
        ret, frame = self.cap.read()
        if not ret:
            return None
            
        # 编码为 JPEG 减少传输量
        _, buffer = cv2.imencode('.jpg', frame, [cv2.IMWRITE_JPEG_QUALITY, 80])
        return buffer.tobytes()
    
    def stop(self):
        """停止视频采集"""
        self.is_running = False
        if self.cap is not None:
            self.cap.release()
            logger.info("视频采集已停止")


class FrameSender:
    """帧发送器 - 通过 socket 将视频帧发送到 Jetson"""
    
    def __init__(self, jetson_ip: str, jetson_port: int = 9999):
        self.jetson_ip = jetson_ip
        self.jetson_port = jetson_port
        self.sock: Optional[socket.socket] = None
        self.is_connected = False
        
    def connect(self) -> bool:
        """连接到 Jetson 服务器"""
        try:
            self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.sock.connect((self.jetson_ip, self.jetson_port))
            self.is_connected = True
            logger.info(f"已连接到 Jetson: {self.jetson_ip}:{self.jetson_port}")
            return True
        except Exception as e:
            logger.error(f"连接 Jetson 失败: {e}")
            return False
    
    def send_frame(self, frame_bytes: bytes) -> bool:
        """发送一帧图像"""
        if not self.is_connected or self.sock is None:
            return False
            
        try:
            # 发送帧长度
            data = pickle.dumps(frame_bytes)
            self.sock.sendall(struct.pack("L", len(data)) + data)
            return True
        except Exception as e:
            logger.error(f"发送帧失败: {e}")
            return False
    
    def close(self):
        """关闭连接"""
        if self.sock is not None:
            self.sock.close()
            self.is_connected = False
            logger.info("已断开与 Jetson 的连接")


def capture_and_send(capturer: VideoCapturer, sender: FrameSender):
    """捕获并发送视频流的主循环"""
    if not capturer.start():
        return
    
    if not sender.connect():
        capturer.stop()
        return
    
    logger.info("开始视频流传输...")
    
    try:
        while capturer.is_running:
            frame = capturer.read()
            if frame is not None:
                sender.send_frame(frame)
    except KeyboardInterrupt:
        logger.info("用户中断视频传输")
    finally:
        capturer.stop()
        sender.close()
