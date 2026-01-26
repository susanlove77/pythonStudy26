# Member객체를 CRUD 기능을 넣는다.
# 메뉴 구현
# 텍스트파일 처리 (파일 읽기, 파일 저장)
# 회원가입, 로그인, 로그아웃, 회원수정, 회원탈퇴
import os

from Member import Member # 회원 객체 추가연결 / Member파일(모듈)에서 Member라는 이름(클래스)를 가져온다
# 사용법 member = Member() -> 객체가 생성됨
#       member.필드/메서드 = ???? 필드 : 객체가 가진 데이터 / 메서드: 객체가 할 수 있는 기능

class MemberService: # MemberService=회원 전체 관리
    def __init__(self, file_name="members.txt"): # members.txt = 회원 데이터 저장소
    # 클래스가 생성할때 초기값 관리
        self.file_name = file_name
        self.members = []  # 회원들을 리스트로 만들어 Member()객체를 담는다.
        self.session = None # 로그인상태를 담당(members의 인덱스 보관용) 아직 아무도 로그인 안함
        self.load_members() # 아래쪽에 메서드 호출 / 파일에 있는 회원 정보를 메모리로 불러옴

    def run(self):
        run = True
        while run:
            self.main_menu()    #메뉴 출력
            sel = input(">>> ") # 사용자 입력

            if sel == "1": self.member_add()
            elif sel == "2": self.member_login()
            elif sel == "3": self.member_logout()
            elif sel == "4": self.member_modify()
            elif sel == "5": self.member_delete()
            elif sel == "9": run = False
            else :
                print("잘못 입력하셨습니다.")

    def load_members(self): # 파일에서 메모리로 불러온다.
        if not os.path.exists(self.file_name): # 맨위에 import os # 파일이 없으면 새로 만들고 종료
            self.save_members()
            return

        self.members = [] # 메모리에 남은 값을 초기화 # 파일 한줄씩 읽음
        # 기존에 메모리에 있던 회원 목록을 싹 지움
        # 필요한 이유: 프로그램 다시 실행하거나 파일을 다시 읽을 때 중복으로 쌓이는 걸 방지
        # # 초기화 안 하면
        # ["hong", "kim", "hong", "kim"]  ❌
        # # 초기화 하면
        # ["hong", "kim"] ✅

        with open(self.file_name, "r", encoding="utf-8") as f: # 회원정보파일을 (r)읽기모드로 연다
            for line in f: # 리스트에 저장 # 파일을 한줄씩 읽는다
                self.members.append(Member.from_line(line))
                # (Member.from_line(line) 문자열에서 회원 객체로 변환
                # -> 파일에 있는 글자 데이터를, 프로그램에서 다루기 쉬운 객체로 바꾸는 것
                # "hong,1234,홍길동\n"
                # → Member("hong", "1234", "홍길동")
                #  self.members.append -> 변환된 회원 객체를 회원 목록 리스트에 추가
                #                   Member객체에 .from_line() 메서드 실행
                #                               1줄을 가져와 클래스로 만듬
                #    members리스트 뒷부분에 추가
                # 파일에 저장된 회원 정보를 한 줄씩 읽어서
                # 회원 객체로 바꾼 뒤 메모리에 리스트로 저장한다
    def main_menu(self):
        print("""
==== 회원관리 프로그램 (Member 객체 기반) ====
1. 회원가입
2. 로그인
3. 로그아웃
4. 회원정보수정
5. 회원탈퇴
9. 종료
        """)

    def member_add(self):
        print("\n[회원가입]")
        uid = input("아이디 : ")

        if self.find_member(uid): # 자주쓰는 중복코드로 메서드 처리함!!!
            # 입력한 uid(아이디)를 가진 회원이 이미 존재하는지 검사
            print("이미 존재하는 아이디")
            return

        pw = input("비밀번호 : ")
        name = input("이름 : ")
        role = "user"

        self.members.append(Member(uid, pw, name, role))
        #                   Member클래스의 init메서드로 바로 들어가 객체 생성
        self.save_members() # 메모리에서 파일로 저장
        self.load_members() # 파일에서 다시 메모리 불러옴
        print("회원가입 완료")

    def member_login(self):
        print("\n[로그인]")
        uid = input("아이디: ")
        pw = input("비밀번호: ")

        member = self.find_member(uid)
        # 회원 목록(self.members)에서 아이디가 uid인 회원이 있는지 찾아서
        # 찾으면 그 Member 객체를 반환, 없으면 None 반환
        # 반환된 값을 member라는 변수에 저장 / 즉, 찾은 회원 객체를 변수에 담는다

        if not member:
            print("존재하지 않는 아이디")
            return # return -> 함수 종료, 아래 코드 실행 안 함

        if not member.active:
            print("비활성화 계정")
            return

        if member.pw == pw:
            self.session = member # self.session = 현재 로그인한 회원 정보를 저장
            print(f"{member.name}님 로그인 성공({member.role})")  #f :문자열 안에 변수 값을 바로 넣고 싶을 때 사용

            if member.role == "admin":
                self.member_admin()  # 관리자용 메서드로 들어감
        else:
            print("비밀번호 오류")

    def member_logout(self):
        self.session = None
        print("로그아웃 완료")

    def member_modify(self):
        if not self.session:
            print("로그인 필요")
            self.member_login()
            return
        print("1.이름 변경")
        print("2. 비밀번호 변경")
        sel = input("선택 :")

        if sel == "1":
            self.session.name = input("새 이름: ")
        elif sel == "2":
            self.session.pw = input("새 비밀번호: ")

        self.save_members()
        print("수정 완료")

    def member_delete(self):
        if not self.session:     # self.session = 현재 로그인한 회원 정보를 저장
            print("로그인 필요")
            return

        print("1. 완전 탈퇴")
        print("2. 비활성화")
        sel = input("선택")

        if sel == "1":
            self.members.remove(self.session)
        elif sel == "2":
            self.session.active = False

        self.session = None
        self.save_members()
        print("처리 완료")

    # 파일 저장용 코드
    def save_members(self):
        with open(self.file_name, "w", encoding="utf-8") as f:
            for member in self.members:
                f.write(member.to_line())
                #       Member객체
                #       member 객체의 to_line()메서드를 사용하여 1줄씩 기록

    # id를 이용해 members에서 찾는 공통 메서드
    def find_member(self, uid):
        for member in self.members:
        # members 리스트에서 1개씩 member객체를 가져와
            if member.id == uid: # 가져온 member객체.id와 전달받은 id가 같은지
                #member.id → 그 회원 객체의 아이디 #uid → 우리가 찾고 싶은 아이디
                # 의미: “이 회원이 내가 찾는 회원인가?” 확인
                print(member.name ,"님을 찾았습니다.")
                # 예전에는 member[2]으로 찾는데 지금은 변수명으로 찾을 수 있음

                return member # 같은게 있으면 member객체를 리턴 의미: 찾았다! 이 회원 객체를 돌려준다”
        return None # None으로 리턴
        # “회원 리스트에서 특정 아이디를 찾아서, 있으면 그 사람 객체를 돌려주고, 없으면 None을 돌려준다”
    def member_admin(self):
        # role = "admin"에 진입 가능한 메서드
        subrun = True
        while subrun:
            print("\n[관리자 메뉴]")
            print("1. 회원리스트 조회")
            print("2. 비밀번호 변경")
            print("3. 블랙리스트 처리")
            print("4. 권한 변경")
            print("9. 종료")

            sel = input("선택: ")

            # 회원 목록 보기
            if sel == "1":
                self.show_member_list()  # 회원 목록을 화면에 보여주는 기능

            #비밀번호 변경
            elif sel == "2":
                uid= input("대상 아이디: ")
                member = self.find_member(uid)
                if member:
                    member.pw = input("새 비밀번호: ")
                    self.save_members()
                    print("비밀번호 변경 완료")
                else:
                    print("회원 없음")

            # 블랙리스트
            elif sel == "3":
                uid = input("대상 아이디:")
                member = self.find_member(uid)
                if member:
                    member.active = False
                    self.save_members()
                    print("블랙리스트 처리 완료")
                else:
                    print("회원 없음")

            # 권한 변경
            elif sel == "4":
                uid = input("대상 아이디: ")
                member = self.find_member(uid)
                if member:
                    member.role = input("admin/manager/user :")
                    self.save_members()
                    print("권한 변경 완료")
                else:
                    print("회원 없음")

            # 프로그램 종료
            elif sel == "9":
                subrun = False

    def show_member_list(self):
        # 관리자가 볼수 있는 회원 리스트
        print("\n[회원목록]")
        print("-"*60)
        print(f"{'ID':10} {'이름':10} {'권한':10} {'상태'}")
        print("-"*60)
        # {'ID':10} → 문자열(ID)을 최소 10칸 폭으로 출력
        for member in self.members:
        # members 리스트에 있는 객체를 하나씩 가져와 member에 넣음
            status = "활성" if member.active else "비활성"
            # member.active == True면 status변수에 "활성"을 넣고 아니면 "비활성"
            print(f"{member.id :10} {member.name :10} {member.role :10} {status}")
            #                                                          "활성","비활성"
            # members 중에 한 회원 아이디 이름 권한 활성유무
        print("-"* 60)