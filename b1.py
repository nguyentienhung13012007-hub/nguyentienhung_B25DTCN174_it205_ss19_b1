# chương trình in ran dòng đó vì choia cho 0 sẽ bị lỗi 
# nếu bỏ qua thì sẽ in ra ValueError . vì dữ liệu là 1 chuỗi chữ thì không ép kiểu về int đc 
# cách đặt tên biến như bài là không được chuẩn clean code đổi thành :player_stats_list,player_record,player_name,kills,deaths,assists
# lợi ích của tách là có thể tái sử dụng nhiều lần ,dễ bảo trì 
# code:
tournament_data = [
    ("Faker", "10", "2", "8"),       
    ("ShowMaker", "15", "0", "10"),  
    ("Chovy", "12", "ba", "5"),      
    ("Guma", "8", "1", "12")         
]

def calculate_kda(kills: int, deaths: int, assists: int) -> float:
    """
    Hàm chuyên biệt để tính toán chỉ số KDA.
    Ném ra ZeroDivisionError nếu deaths == 0 để hàm gọi xử lý.
    """
    if deaths == 0:
        raise ZeroDivisionError
    return (kills + assists) / deaths

def process_tournament_kda(player_stats_list):
    print("--- BẢNG XẾP HẠNG KDA ---")
    
    for player_record in player_stats_list:
        player_name = player_record[0]
        kills_str = player_record[1]
        deaths_str = player_record[2]
        assists_str = player_record[3]
        
        try:
            kills = int(kills_str)
            deaths = int(deaths_str)
            assists = int(assists_str)
            
            kda = calculate_kda(kills, deaths, assists)
            print(f"Tuyển thủ {player_name} có chỉ số KDA là: {kda:.1f}")
            
        except ZeroDivisionError:
            print(f"[{player_name}]: KDA Hoàn hảo (Perfect Game)!")
            continue 
        except ValueError:
            print(f"[{player_name}]: Lỗi dữ liệu không hợp lệ!")
            continue  
if __name__ == "__main__":
    process_tournament_kda(tournament_data)