list_baller = [{
    "ma_CT": "CT007",
    "ho_ten": "Nguyen Quang Hai",
    "so_tran": 10,
    "ban_thang": 5,
    "kien_tao": 4,
    "quy_doi": 33,
    "phan_loai": "trụ cột đội bóng"
    
}]
def phan_loai(diem_hieu_suat) :
    if diem_hieu_suat >= 50 :
        return "ngôi sao đẳng cấp"
    if diem_hieu_suat >= 30 :
        return " trụ cột đội bóng"
    if diem_hieu_suat >= 15 :
        return "dự bị chiến lược"
    else :
        return"cần thanh lý/ cho mượn"
def quy_doi(tran_dau, so_ban_thang, so_kien_tao) :
    diem_hieu_suat = 0
    diem_hieu_suat = (tran_dau * 1) + (so_ban_thang * 3) + (so_kien_tao * 2)
    return diem_hieu_suat
def read_baller(baller_list) :
    if len(baller_list) == 0 :
        print("danh sách cầu thủ đang trống")
    for football in baller_list :
        print(f"mã CT: {football["ma_CT"]}| họ tên: {football["ho_ten"]}| số trận: {football["so_tran"]}| số bàn thắng: {football["ban_thang"]}| kiến tạo: {football["kien_tao"]}| điểm hiệu suất: {football["quy_doi"]}| phân loại phong độ: {football["phan_loai"]}")

def create_baller(baller_list) :
    id = input("nhập mã cầu thủ cần thêm: ")
    flag = False
    for football in baller_list :
        if football["ma_CT"] == id :
            flag = True
            print("mã cầu thủ đã tồn tại")
            break
    if flag == False :
    
        name = input("nhập tên cầu thủ cần thêm : ")
        if name == "" :
            print("tên cầu thủ không được để trống")
        tran_dau = int(input("nhập số trận đấu: "))
        if tran_dau < 0 or tran_dau > 50 :
            print("số trận đấu không hợp lệ")    
        so_ban_thang = int(input("nhập số bàn thắng: "))
        if so_ban_thang < 0 :
            print("số bàn thắng không hợp lệ")  
        so_kien_tao = int(input("nhập số kiến tạo: "))
        if so_kien_tao < 0 :
            print("số kiến tạo không hợp lệ")
        diem_quy_doi = quy_doi(tran_dau, so_ban_thang, so_kien_tao)
        xep_loai = phan_loai(diem_quy_doi)
        new_baller = {"ma_CT": id,
                       "ho_ten": name,
                       "so_tran": tran_dau, 
                        "ban_thang": so_ban_thang,
                        "kien_tao": so_kien_tao,
                        "quy_doi": diem_quy_doi,
                        "phan_loai": xep_loai
                        }
        baller_list. append(new_baller)
def update_baller(baller_list) :
    new_id = input("nhập mã cầu thủ cần cập nhật: ").strip()
    flag = False 
    for football in baller_list :
        if football["ma_CT"] == new_id :
            flag = True 
            so_tran_moi = int(input("số trận: "))
        if so_tran_moi < 0 or so_tran_moi > 50 :
            print("số trận đấu không hợp lệ")  
        so_ban_thang_moi = int(input("số bàn thắng: "))
        if so_ban_thang_moi < 0 :
            print("số bàn thắng không hợp lệ")  
        so_kien_tao_moi = int(input("số kiến tạo: "))
        if so_kien_tao_moi < 0 :
            print("số kiến tạo không hợp lệ")
        diem_quy_doi = quy_doi(so_tran_moi, so_ban_thang_moi, so_kien_tao_moi)
        xep_loai = phan_loai(diem_quy_doi)
        for football in baller_list :
            football["ma_CT"] = new_id
            football["so_tran"] = so_tran_moi
            football["ban_thang"] = so_ban_thang_moi
            football["kien_tao"] = so_kien_tao_moi
            football["quy_doi"] = diem_quy_doi
            football["phan_loai"] = xep_loai
        break
            
    if flag == False :
        print("mã cầu thủ không tồn tại")
        
        
def remove_baller(baller_list) :
    remove_id = input("nhập mã cầu thủ cần xóa: ")
    flag = False 
    for football in baller_list :
        if football["ma_CT"] == remove_id :
            flag = True 
            sure = input(" bạn có chắc chắn muốn xóa cầu thủ này khỏi danh sách không (y/n): "). upper(). strip()
            if sure == "Y" :
                baller_list. remove(football)
                break
    if flag == False :
        print("mã cầu thủ không tồn tại")
        
              
        
     
            
def main() :
    while True :
        choice = input("""
        ----------- QUẢN LÝ CẦU THỦ ----------
        1. HIỂN THỊ DANH SÁCH CẦU THỦ
        2. TIẾP NHẬN CẦU THỦ MỚI
        3. CẬP NHẬT THÔNG TIN VÀ CHỈ SỐ
        4. XÓA CẦU THỦ (THANH LÝ HỢP ĐỒNG)
        5. TÌM KIẾM CẦU THỦ  
        6. THỐNG KÊ PHÂN LOẠI PHONG ĐỘ
        7. ĐÁNH GIÁ PHONG ĐỘ TỰ ĐỘNG
        8. THOÁT CHƯƠNG TRÌNH
        mời bạn nhập lựa chọn (1-8):  """) 
        
        if choice == "1" :
            read_baller(list_baller)  
        if choice == "2" :
            create_baller(list_baller)  
        if choice == "3" :
            update_baller(list_baller)
        if choice == "4" :
            remove_baller(list_baller)
        if choice == "8" :
            print("thoát chương trình")
            break
            
main()   
    