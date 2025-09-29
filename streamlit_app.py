import streamlit as st
import cv2
import numpy as np
from PIL import Image
import io

st.set_page_config(
    page_title="SD线稿提取器",
    page_icon="🎨",
    layout="wide"
)

def canny_edge_detection(image, low_threshold=100, high_threshold=200):
    """Canny边缘检测"""
    try:
        if len(image.shape) == 3:
            gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
        else:
            gray = image
        
        edges = cv2.Canny(gray, low_threshold, high_threshold)
        edges = 255 - edges
        return edges
    except Exception as e:
        st.error(f"Canny检测错误: {e}")
        return image

def sobel_edge_detection(image):
    """Sobel边缘检测"""
    try:
        if len(image.shape) == 3:
            gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
        else:
            gray = image
        
        sobel_x = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
        sobel_y = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)
        sobel_magnitude = np.sqrt(sobel_x**2 + sobel_y**2)
        sobel_magnitude = np.uint8(sobel_magnitude / sobel_magnitude.max() * 255)
        sobel_magnitude = 255 - sobel_magnitude
        
        return sobel_magnitude
    except Exception as e:
        st.error(f"Sobel检测错误: {e}")
        return image

def laplacian_edge_detection(image):
    """Laplacian边缘检测"""
    try:
        if len(image.shape) == 3:
            gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
        else:
            gray = image
        
        laplacian = cv2.Laplacian(gray, cv2.CV_64F)
        laplacian = np.uint8(np.absolute(laplacian))
        laplacian = 255 - laplacian
        
        return laplacian
    except Exception as e:
        st.error(f"Laplacian检测错误: {e}")
        return image

def adaptive_threshold(image):
    """自适应阈值"""
    try:
        if len(image.shape) == 3:
            gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
        else:
            gray = image
        
        adaptive = cv2.adaptiveThreshold(
            gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11, 2
        )
        adaptive = 255 - adaptive
        
        return adaptive
    except Exception as e:
        st.error(f"自适应阈值错误: {e}")
        return image

def morphological_edges(image):
    """形态学边缘检测"""
    try:
        if len(image.shape) == 3:
            gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
        else:
            gray = image
        
        kernel = np.ones((3,3), np.uint8)
        erosion = cv2.erode(gray, kernel, iterations=1)
        edges = gray - erosion
        edges = 255 - edges
        
        return edges
    except Exception as e:
        st.error(f"形态学检测错误: {e}")
        return image

def main():
    st.title("🎨 SD线稿提取器 - 云端版")
    st.markdown("使用5种最佳方法提取图案线稿")
    
    # 侧边栏参数设置
    with st.sidebar:
        st.header("⚙️ 参数设置")
        
        method = st.selectbox(
            "选择提取方法",
            ["Canny边缘检测", "Sobel边缘检测", "Laplacian边缘检测", "自适应阈值", "形态学边缘"]
        )
        
        low_threshold = st.slider("低阈值", 0, 255, 100, help="Canny边缘检测的低阈值")
        high_threshold = st.slider("高阈值", 0, 255, 200, help="Canny边缘检测的高阈值")
    
    # 主界面
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.header("📤 上传图片")
        uploaded_file = st.file_uploader(
            "选择图片文件",
            type=['png', 'jpg', 'jpeg'],
            help="支持PNG、JPG、JPEG格式"
        )
        
        if uploaded_file is not None:
            # 显示原图
            image = Image.open(uploaded_file)
            st.image(image, caption="原始图片", use_column_width=True)
            
            # 转换为numpy数组
            image_array = np.array(image)
    
    with col2:
        st.header("📤 提取结果")
        
        if uploaded_file is not None:
            # 处理图片
            if method == "Canny边缘检测":
                result = canny_edge_detection(image_array, low_threshold, high_threshold)
            elif method == "Sobel边缘检测":
                result = sobel_edge_detection(image_array)
            elif method == "Laplacian边缘检测":
                result = laplacian_edge_detection(image_array)
            elif method == "自适应阈值":
                result = adaptive_threshold(image_array)
            elif method == "形态学边缘":
                result = morphological_edges(image_array)
            
            # 显示结果
            result_image = Image.fromarray(result, mode='L')
            st.image(result_image, caption=f"{method}结果", use_column_width=True)
            
            # 下载按钮
            buf = io.BytesIO()
            result_image.save(buf, format='PNG')
            byte_im = buf.getvalue()
            
            st.download_button(
                label="💾 下载线稿",
                data=byte_im,
                file_name=f"lineart_{method}.png",
                mime="image/png"
            )
    
    # 显示所有方法的结果
    if uploaded_file is not None:
        st.header("🔍 所有方法对比")
        
        methods = ["Canny边缘检测", "Sobel边缘检测", "Laplacian边缘检测", "自适应阈值", "形态学边缘"]
        results = []
        
        for method_name in methods:
            if method_name == "Canny边缘检测":
                result = canny_edge_detection(image_array, low_threshold, high_threshold)
            elif method_name == "Sobel边缘检测":
                result = sobel_edge_detection(image_array)
            elif method_name == "Laplacian边缘检测":
                result = laplacian_edge_detection(image_array)
            elif method_name == "自适应阈值":
                result = adaptive_threshold(image_array)
            elif method_name == "形态学边缘":
                result = morphological_edges(image_array)
            
            results.append((method_name, Image.fromarray(result, mode='L')))
        
        # 显示对比结果
        cols = st.columns(5)
        for i, (method_name, result_img) in enumerate(results):
            with cols[i]:
                st.image(result_img, caption=method_name, use_column_width=True)

if __name__ == "__main__":
    main()
