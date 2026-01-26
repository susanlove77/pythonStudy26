import os

class ItemService:# 객체를 담당하는 클래쓰 사용법은 변수 = MemberManager() 생성

    # 클래스에서 self는 객체의 주소를 가지고 있음.
    # def__init__(self) 클래스 구현시 필수
    def __init__(self, file_item="items.txt"): # 객체 생성시 만드는 기본값 (생성자)
        self.file_item = file_item
        # self.file_name = file_name # 객체에 파일이름을 넣는다
        self.items = []          # 객체에 items리스트를 만든다
        self.session = None        # 객체에 session변수를 만들고 기본값으로 None 처리(정수)
        self.load_items()        # 아래에 선언된 load_items() 메서드를 호출한다.

        # ===============================
        # 파일 로드
        # ===============================
    def load_items(self):  # 앞으로 만들 메서드는 ()괄호 안에 self가 필수
            self.items = []  # 빈배열로 생성 (혹시나, 이전에 리스트가 남아있을 수 있음)

            if not os.path.exists(self.file_item):  # 동일 디렉토리에 파일명이 없으면?
                self.save_items()  # save_items()메서드를 호출 (open()으로 파일생성)
                return  # load_items() 메서드를 빠져나와라

            with open(self.file_item, "r", encoding="utf-8") as f:
                #      members.txt   읽기전용   한글처리 필수  -> f라는 변수에 넣어라
                for line in f:  # f변수에 있는 파일 객체를 줄단위로 반복함
                    data = line.strip().split("|")
                    data[1] = int(data[1])
                    data[2] = int(data[2])
                    # 1줄 읽은 값을 엔터 제거하고 |를 기준으로 잘라 -> 1차원 리스트로 생성
                    # ["점프투 파이썬","3000원","40","교재"]
                    self.items.append(data)
                # 2차원 배열인 members 맨뒤에 추가해라 for문 종료할때까지

        # ===============================
        # 파일 저장
        # ===============================
    def save_items(self):  # members 2차원 리스트 값을 파일로 덮어쓴다.
        # 왜? 파일 처리는 수정하지 않는다. r,(읽기 전용),w( 덮어쓰기 ),a(마지막에 추가)
        with open(self.file_item, "w", encoding="utf-8") as f:
            #      members.txt    덮어쓰기       한글처리  -> f 변수에 넣어라
            for i in self.items:  # 메모리에 있는 members2차원 리스트를 1줄씩 가져와
                # m변수에 넣어라
                # i=      ["1","점프투 파이썬","3000원","40","교재"]
                f.write(f"{i[0]}|{i[1]}|{i[2]}|{i[3]}\n")
                #     "1","점프투 파이썬","3000원","40","교재엔터 -> write 저장
                #                                        -> for 종료될때 까지

        # ===============================
        # 새 상품등록
        # ===============================
    def new_item(self):  # self는 클래스의 객체 주소
        print("\n[새 상품 등록]")
        name = input("상품명: ")  # 키보드로 입려한 값을 uid변수에 넣음
        price = int(input("가격:"))
        qty = int(input("수량: "))

        print("1. 교재 2.문구,필기용품 3컴퓨터 주변 기기.4.기출문제집")
        cat_num = input("카테고리 선택: ")

        if cat_num == "1":
            cat = "교재"

        elif cat_num == "2":
            cat = "문구,필기용품"

        elif cat_num == "3":
            cat = "컴퓨터 주변 기기"

        elif cat_num == "4":
            cat = "기출문제집"

        else:
            print("잘못된 카테고리 선택")
            return

        self.items.append([name, price, qty, cat])
        self.save_items()  # 파일로 저장
        self.load_items()
        print("상품 등록 완료")

    # ===============================
    # 전체 상품 목록
    # ===============================
    def item_list(self):
        #( 번호 | 상품명 | 가격 | 수량 | 카테고리 )
        for i, item in enumerate (self.items):
            print(f"{item[0]},{item[1]},{item[2]},{item[3]}")

    # ===============================
    # 상품 상세 보기
    # ===============================
    def item_view (self):
        print("\n[상품 상세 정보]: ")
        print("1.상품명:")
        print("2.가격")
        print("3.수량:")
        print("4.카테고리:")

        print("9.종료")

        sel = input("선택: ")
        it = input("고른 상품: ")

        for i in self.items:
            if i[0] == it:
                if sel == "1":
                    i[1] = input("상품명: ")
                elif sel == "2":
                    i[2] = input("가격: ")
                elif sel == "3":
                    i[3] = input("수량: ")
                elif sel == "4":
                    i[4] = input("카테고리: ")


                self.save_items()
                self.load_items()
                print("상품 자세히 보기 완료")
                return

        print("해당 상품 없음")

    # ===============================
    # 상품 수정하기
    # ===============================
    def item_modify(self):
        if self.session is None:  # 현재 session에 값이 None이면??
            print("수정할 상품 번호: ")
            return

        print("\n[상품 수정]")
        print("1. 상품명")
        print("2. 가격")
        print("3. 수량")


        sel = input("선택 : ")

        if sel == "1":  # 이름변경
            self.items[self.session][1] = input("수정한 상품명 : ")
            # 2차원 배열   로그인 인덱스  이름필드
        elif sel == "2":
            self.items[self.session][2] = int(input("수정한 가격 : "))
            # 2차원 배열   로그인 인덱스  암호필드
        elif sel == "3":
            self.items[self.session][3] = int(input("수정한 수량 :"))

        self.save_items()
        print("수정 완료")

    # ===============================
    # 상품 품절 처리
    # ===============================
    def item_delete(self):
        if self.session is None:
            print("품절할 상품 번호:")
            return

        print("\n[상품 품절]")
        print("1. 상품 품절")
        print("2. 존재하지 않는 상품")

        sel = input("선택 : ")

        if sel == "1":
            self.items.pop(self.session)
        elif sel == "2":
            self.items[self.session][4] = False

        self.session = None
        self.save_items()  # 파일로 저장
        self.load_items()  # 다시 파일에 있는 내용 불러오기
        print("처리 완료")

    # ===============================
    # 메뉴
    # ===============================
    def main_menu(self):
        print("""
    ==== 회원관리 프로그램 (Class 기반) ====
    1.상품 등록
    2.상품 리스트
    3.상품 자세히 보기
    4.상품 수정하기
    5.상품 삭제하기
    9.종료 
    """)
    # ===============================
    # 실행
    # ===============================
    def run(self):
        while True:
            self.main_menu()
            sel = input(">>> ")
            if sel == "1":
                self.new_item()
            elif sel == "2":
                self.item_list()
            elif sel == "3":
                self.item_view()
            elif sel == "4":
                self.item_modify()
            elif sel == "5":
                self.item_delete()
            elif sel == "9":
                break
