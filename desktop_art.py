import cv2
import numpy as np
import os

def process_desktop_image(image_path):
    if not os.path.exists(image_path):
        print(f"错误: 找不到文件 {image_path}")
        print("请截取一张桌面全屏图，命名为 desktop.png 放在此脚本同一目录下。")
        return

    # 读取图片
    img = cv2.imread(image_path)
    if img is None:
        print("无法读取图片，请检查文件格式。")
        return

    height, width = img.shape[:2]
    print(f"正在处理图片: {width}x{height} ...")

    # --- 效果 1: 梦幻高斯模糊 (Frosted Glass) ---
    # 核越大，模糊越强。 (51, 51) 是模糊核大小
    blur_img = cv2.GaussianBlur(img, (99, 99), 30)
    cv2.imwrite("desktop_output_1_blur.jpg", blur_img)
    print("生成完成: desktop_output_1_blur.jpg (高斯模糊)")

    # --- 效果 2: 涂抹/油画抽象风格 (Abstraction) ---
    # 使用双边滤波重复多次，可以去除纹理（文字）保留边缘（图标形状）
    # 这比普通油画算法运行更快，且更适合保留图标阵列感
    abstraction = img.copy()
    # 第一次降噪
    abstraction = cv2.bilateralFilter(abstraction, 9, 75, 75)
    # 缩小一点再处理，类似缩略图效果，更能隐藏文字
    small = cv2.resize(abstraction, (width // 2, height // 2))
    for _ in range(5):  # 重复多次抹平细节
        small = cv2.bilateralFilter(small, 9, 75, 75)
    # 放大回原图
    abstraction = cv2.resize(small, (width, height), interpolation=cv2.INTER_NEAREST)
    
    # 再次模糊一点点消除锯齿
    abstraction = cv2.medianBlur(abstraction, 7)
    
    cv2.imwrite("desktop_output_2_abstract.jpg", abstraction)
    print("生成完成: desktop_output_2_abstract.jpg (推荐：抽象涂抹风)")

    # --- 效果 3: 像素马赛克 (Pixel Art) ---
    # 先缩小，再放大，丢失细节
    pixel_size = 20  # 像素块大小，越大越模糊
    tiny = cv2.resize(img, (width // pixel_size, height // pixel_size), interpolation=cv2.INTER_LINEAR)
    pixel_art = cv2.resize(tiny, (width, height), interpolation=cv2.INTER_NEAREST)
    
    cv2.imwrite("desktop_output_3_pixel.jpg", pixel_art)
    print("生成完成: desktop_output_3_pixel.jpg (像素风)")

    print("\n所有图片处理完毕！")

if __name__ == "__main__":
    # 默认读取当前目录下的 desktop.png
    # 如果你的截图是 jpg，请在这里修改文件名
    input_file = "desktop.png" 
    process_desktop_image(input_file)

