data = [
    ("Levi", 120, 2500),
    ("SofM", 150),
    ("Optimus", 100, "N/A")
]


def calculate_bonus(matches, mmr):
    """Tính toán và trả về số lượng RP thưởng cuối mùa."""
    return (int(matches) * 10) + (int(mmr) * 0.5)


def process_bonuses(player_records):
    """Duyệt danh sách hồ sơ, tính toán tiền thưởng và bẫy lỗi dữ liệu bẩn."""
    print("--- BẢNG TÍNH THƯỞNG RP ---")
    
    for record in player_records:
        name = record[0]
        
        try:
            matches = record[1]
            mmr = record[2]
            
            bonus = calculate_bonus(matches, mmr)
            print(f"Tuyển thủ {name} nhận được {bonus} RP")
            
        except IndexError:
            print(f"{name}: Lỗi - Hồ sơ bị thiếu thông tin!")
            continue
            
        except ValueError:
            print(f"{name}: Lỗi - Dữ liệu MMR không hợp lệ!")
            continue


if __name__ == "__main__":
    process_bonuses(data)