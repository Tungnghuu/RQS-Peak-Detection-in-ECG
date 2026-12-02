import os
import matplotlib.pyplot as plt
import numpy as np
import wfdb
import neurokit2 as nk2
from matplotlib.ticker import MultipleLocator

def setup_medical_ecg_grid(ax, xlim=(0, 3), ylim=(-1, 1.6)):
    """
    Cấu hình trục tọa độ Matplotlib thành lưới giấy in điện tim tiêu chuẩn lâm sàng.
    - Trục X (Thời gian): 1 ô lớn = 0.2s, 1 ô nhỏ = 0.04s (Tốc độ 25 mm/s)
    - Trục Y (Biên độ): 1 ô lớn = 0.5 mV, 1 ô nhỏ = 0.1 mV (Định chuẩn 10 mm/mV)
    - Aspect Ratio = 0.4 đảm bảo các ô lưới luôn là hình vuông tuyệt đối.
    """
    # 1. Định vị các đường lưới (Locators)
    # Trục X: 1 ô lớn = 0.2s, 1 ô nhỏ = 0.04s
    ax.xaxis.set_major_locator(MultipleLocator(0.2))
    ax.xaxis.set_minor_locator(MultipleLocator(0.04))

    # Trục Y: 1 ô lớn = 0.5 mV, 1 ô nhỏ = 0.1 mV
    ax.yaxis.set_major_locator(MultipleLocator(0.5))
    ax.yaxis.set_minor_locator(MultipleLocator(0.1))

    # 2. Định dạng kiểu dáng và màu sắc lưới giấy ECG
    ax.grid(True, which="both", zorder=1)
    ax.grid(True, which="major", color="#ff9999", linestyle="-", linewidth=1.0)
    ax.grid(True, which="minor", color="#ffcccc", linestyle="-", linewidth=0.5)

    # 3. Ép tỷ lệ hiển thị chia đều ô lưới vuông (0.04s / 0.1mV = 0.4)
    ax.set_aspect(0.4)

    # 4. Giới hạn khung nhìn góc vẽ
    if xlim: ax.set_xlim(xlim)
    if ylim: ax.set_ylim(ylim)

    # 5. Tên trục hiển thị
    ax.set_xlabel("Time (s)", fontsize=11)
    ax.set_ylabel("Amplitude (mV)", fontsize=11)



# Đường dẫn thư mục dữ liệu cục bộ
local_folder = "./mitdb_dataset"
record_id = "100"
full_record_path = os.path.join(local_folder, record_id)
sample_from = 0
sample_to = 5000

# Read data
record = wfdb.rdrecord(full_record_path, sample_from, sample_to)
annotation = wfdb.rdann(full_record_path, "atr", sample_from, sample_to)

# Trích xuất tín hiệu thô (Raw) và lọc nhiễu (Cleaned)
raw_signal = record.p_signal[:, 0]
cleaned_signal = nk2.ecg_clean(raw_signal, sampling_rate=record.fs, method="neurokit")
time = np.arange(len(cleaned_signal)) / record.fs

# 2. Khởi tạo Figure và Axes vẽ đồ thị
fig, ax = plt.subplots(figsize=(14, 6))

# Vẽ đường nền tín hiệu Raw
ax.plot(time, raw_signal, label="Raw ECG", color="#999999", linewidth=1.0, alpha=0.7, zorder=2)

# Vẽ đường tín hiệu sạch Cleaned
ax.plot(time, cleaned_signal, label="Cleaned ECG", color="black", linewidth=1.2, zorder=2)

# Vẽ các điểm sự kiện lâm sàng Annotations
# ax.scatter(
#     annotation.sample / record.fs,
#     cleaned_signal[annotation.sample],
#     color="red",
#     marker="*",
#     s=100,
#     label="Annotations",
#     zorder=3
# )

setup_medical_ecg_grid(ax)

# 4. Thẩm mỹ bổ sung cho tiêu đề và chú thích
ax.set_title(f"Record {record_id}", fontsize=14, fontweight="bold", pad=15)
ax.legend(loc="upper right", frameon=True, facecolor="white", edgecolor="none")

plt.tight_layout()
plt.show()