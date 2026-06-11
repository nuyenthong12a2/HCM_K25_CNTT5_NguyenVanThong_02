products = [
    {
        "ID":"SP001",
        "Name_product":"Chuột không dây Logitect",
        "Price" : 250000,
        "quantity": 15,
        "Safety_Stock":20,
        "Total_stock":375000,
        "Status_stock":"Cảnh báo"
    }
]

# Chức năng 1 : Hiển thị 
def display_product():
    print ("\n Hiển thị danh sách trong kho hàng")
    if not product == "0":
        print ("Hiện tại chưa có đơn hàng nào ở trống kho")
        return 
    print ("--------DANH SÁCH ĐƠN HÀNG TRONG KHO -----------")
    print (f"['ID']:<10| ["Name_product"]:<15 | ["Price":<15] | ["Quantity":<10]| ["Stack_lack_of":<20] | ["Total_Sotck":>15]"|["status_Stock"]:"Cảnh báo")
    for p in products :
           print (f"[{'Mã định danh sản phẩm : < 10'}]| {'Tên sản phẩm/Hàng hóa :< 10 '} | {'Đơn giá : < 10 '} | {'Số lượng tồn kho hiện tại : <15'} | {'Tổng giá trị tồn kho': >15} | {'Trạng thái tồn kho '}: >15   ")  

# Chức năng 2 : Khai báo sản phẩm mới 
def add_product():
    print ("----- Thêm sản mới vào trong kho hàng -------")
    if not products == '0':
        print ('Hiện tại chưa thêm đơn hàng')
        while True :
      tx_id = input("Nhập mã sản phẩm : ").strip()
       if tx_id == "0":
           print ("Không được để trống !")
           return 
       while True :
           tx_name = input("Nhập tên sản phẩm : ").strip()
           if tx_name == '0':
               print ("Tên sản phẩm không được để trống")
    
    while True :
        price = int(input("Nhập giá tiền : "))
        if price <  0 :
            print ("Số tiền nhập vào phải lớn hơn 0 . Vui lòng kiểm tra lại nhé ")
        else:
            print ("Số tiền hợp lệ.")
            return 
    
    while True : 
        stock = int(input("Nhập số lượng tồn kho hiện tại : "))
        if stock  > 0 :
            print ("Số lượng hàng hóa hàng không được phép giá trị âm .")
        else:
            print ("Không hợp lệ. Số lượng hàng hóa nhập vào không hợp lệ ")
        
        while True :
            Safety_Stock = int(input("Nhập định mức tồn kho tối thiểu : "))
            if Safety_Stock < 0 :
                print ("Định mức nhập vào trong kho phải lớn 0 nhé !")
                return 
            
               
                
# Chức năng 3 : Cập nhật số lượng và giá vốn 

def update_price():
    pass

# Chức năng 4 :  Xóa sản phẩm khỏi danh mục 

def delete_product():
    pass 


# Chức năng 5 : Tìm kiếm sản phẩm 

def search_Product():
    pass

# Chức năng 6 : Thống kê trạng thái kho hàng 

def status_Stock():
    pass

# Chức năng 7 : Phân loại trạng thái tự động 

def automatic ():
    pass 

# 
while True : 
    print ("\n========================================================")
    print ("\n ------ CHƯƠNG TRÌNH QUẢN LÝ KHO HÀNG ----------")
    print ("\n=================================================================")
    print ("1.Hiển thị danh sách kho hàng ")
    print ("2.Khai báo sản phẩm mới ")
    print ("3. Cập nhật số lượng và giá vốn ")
    print ("4. Xóa sản phẩm khỏi danh mục ")
    print ("5. Tìm kiếm sản phẩm ")
    print ("6. Thống kê trạng thái thái kho hàng")
    print ("7. Phân loại trạng thái tự động ")
    print ("8. Thoát chương trình")
    
    choice = int(input("Nhập lựa chọn từ (1-8): "))
    
    if choice == '1':
        def display_product():
     elif if choice == '2':
        def add_product():
            
            
        
    
    
    
