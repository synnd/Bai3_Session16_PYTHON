#  input 
#  hàm display_patients nhận vào patient_list
# Tên Hàm,              Tham số đầu vào (Input),             Dữ liệu trả về (Output)
# display_patients,       patient_list ,                        None,
# validate_gender,        gender_input,                        True / False,
# find_patient_index,    "patient_list (List), patient_id",         int .
# add_patient,            patient_list ,                              None 
# update_diagnosis,       patient_list ,                           None 
# search_by_disease,      patient_list ,                          None,

# Khởi tạo danh sách bệnh nhân ban đầu
patients = [
    ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
    ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]
#  kiểm tra giời tính
def validate_gender(gender_input):
    gender_input = gender_input.strip().lower()
    
    return gender_input in ["nam", "nu"]
#  kiểm tra id 
def find_patient_index(patient_list, patient_id):
    cleaned_id = patient_id.strip().upper()
    # trả về vị trí tìm thấy haowjc -1
    return next((i for i, patient in enumerate(patient_list) if patient[0] == cleaned_id), -1)
#  hiển thị beenhjh nhân
def display_patients(patient_list):
    print("\n----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")
    if not patient_list:
        print("Hiện không có bệnh nhân nào đang điều trị.")
        return
    
    for i, patient in enumerate(patient_list, 1):
        print(f"{i}. Mã: {patient[0]:<5} | Tên: {patient[1]:<15} | Giới tính: {patient[2]:<4} | Bệnh: {patient[3]}")
        
#  thêm bệnh nâhn
def add_patient(patient_list):
    print("\n----- TIẾP NHẬN BỆNH NHÂN MỚI -----")
    
    raw_id = input("Nhập mã bệnh nhân: ").strip()
    if not raw_id:
        print("Mã bệnh nhân không được để trống!")
        return
    if find_patient_index(patient_list, raw_id) != -1:
        print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
        return
        
    raw_name = input("Nhập tên bệnh nhân: ").strip()
    if not raw_name:
        print("Tên bệnh nhân không được để trống!")
        return
        
    while True:
        raw_gender = input("Nhập giới tính Nam/Nu: ").strip()
        if validate_gender(raw_gender):
            break
        else:
            print("Giới tính không hợp lệ, vui lòng nhập lại!")
        
    raw_diagnosis = input("Nhập chẩn đoán bệnh: ").strip()
    if not raw_diagnosis:
        print("Chẩn đoán bệnh không được để trống!")
        return

    final_id = raw_id.upper()
    final_name = raw_name.title()
    final_gender = raw_gender.lower().capitalize()  
    final_diagnosis = raw_diagnosis.capitalize()

    # Thêm vào hệ thống
    new_patient = [final_id, final_name, final_gender, final_diagnosis]
    patient_list.append(new_patient)
    print("\nTiếp nhận bệnh nhân thành công!")
#  cập nhật bệnh nhân 
def update_diagnosis(patient_list):
    print("\n----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")
    raw_id = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()
    
    if not raw_id.strip():
        print("Mã bệnh nhân không được để trống!")
        return
        
    index = find_patient_index(patient_list, raw_id)
    if index == -1:
        print(f"Không tìm thấy hồ sơ mang mã {raw_id}!")
        return
        
    print(f"Tìm thấy bệnh nhân: {patient_list[index][1]}")
    print(f"Chẩn đoán hiện tại: {patient_list[index][3]}")
    
    raw_new_diagnosis = input("Nhập chẩn đoán mới: ").strip().capitalize()
    if not raw_new_diagnosis:
        print("Chẩn đoán bệnh không được để trống!")
        return
        
    # Chuẩn hóa 
    patient_list[index][3] = raw_new_diagnosis
    print("Cập nhật chẩn đoán bệnh thành công!")
#  tìm kiếm bệnh nhân
def search_by_disease(patient_list):
    print("\n----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")
    keyword = input("Nhập từ khóa tên bệnh: ").strip()
    
    if not keyword:
        print("Từ khóa tìm kiếm không được để trống!")
        return
        
    keyword = keyword.lower()
    results = []
    
    for patient in patient_list:
        if keyword in patient[3].lower():
            results.append(patient)
            
    if results:
        print("---- Kết quả tìm kiếm ------")
        for i, p in enumerate(results, 1):
            print(f"{i}. Mã: {p[0]:<5} | Tên: {p[1]:<15} | Giới tính: {p[2]:<4} | Bệnh: {p[3]}")
    else:
        print("Không tìm thấy bệnh nhân nào phù hợp.")
        
    print(f"\nCó tổng cộng {len(results)} bệnh nhân mắc bệnh liên quan đến '{keyword}'.")



while True:
    print("\n===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====")
    print("1. Hiển thị danh sách bệnh nhân")
    print("2. Tiếp nhận bệnh nhân mới")
    print("3. Cập nhật chẩn đoán bệnh theo mã BN")
    print("4. Tìm kiếm và thống kê theo tên bệnh")
    print("5. Thoát chương trình")
    print("===========================================")
    
    choice = input("Nhập lựa chọn của bạn: ").strip()
    
    match choice:
        case "1":
            display_patients(patients)
        case "2":
            add_patient(patients)
        case "3":
            update_diagnosis(patients)
        case "4":
            search_by_disease(patients)
        case "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")
