from PIL import Image
import os

# Danh sách tên các file ảnh bạn đã tải lên
image_files = [
    'img_727db3c6.jpg', 
    'Anh-Man-Hinh-2026-01-04.jpg', 
    '1769830315-chi88868-0845-0728-width1920height1279.jpg', 
    'image.jpg'
]

# Kích thước mong muốn
target_size = (300, 200)

for filename in image_files:
    try:
        # Mở ảnh
        with Image.open(filename) as img:
            # Resize ảnh (ép về đúng 300x200, có thể bị méo hình nếu tỉ lệ gốc khác)
            # Nếu muốn giữ tỉ lệ, bạn có thể dùng img.thumbnail(target_size)
            new_img = img.resize(target_size)
            
            # Lưu ảnh với tên mới để không ghi đè ảnh gốc
            new_filename = f"resized_300x200_{filename}"
            new_img.save(new_filename)
            print(f"Đã xử lý xong: {new_filename}")
            
    except FileNotFoundError:
        print(f"Không tìm thấy file: {filename}")
    except Exception as e:
        print(f"Có lỗi xảy ra với {filename}: {e}")