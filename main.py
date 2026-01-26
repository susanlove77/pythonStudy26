# 대부분 프로그래밍에서 1번이 되는(start) 파일을 main으로 만듬

# 목표 : mbc 아카데미 LMS 프로그램을 만들어보자
# 회원관리 : 시스템담당자, 교수, 행정직원, 학생, 손님, 학부모
# 성적관리 : 교수가 성적 등록,수정,
#           행정 담당자가 학기마다 백업(이전후 삭제)
#           학생은 개인성적일람, 성적 출력
#           손님은 학교소개페이지 열람
#           학부모는 자녀학사관리
# 게시판 : 회원제, 비회원제, 문의사항, Q&A

# 필요한 변수들
run = True # 메인메뉴용 while
# subRun = True # 보조메뉴용 while
session = None # 로그인한 사용자의 인덱스(index)를 기억

# 필요한 리스트
# 회원에 대한 리스트
sns = [1] # 회원에 대한 번호
ids = ["kkw"] # id에 대한 리스트
pws = ["1234"] # 암호에 대한 리스트
group = ["admin"] # 회원등급
# admin (관리자(선생님)), stu(학생), guest(손님)

# 성적에 대한 리스트
pythonScore = []     # 파이썬점수들
dataBaseScore = []   # 데이터베이스 점수들
wwwScore = []        # 프론트 점수들
totalScore =[]       # 총점들
avgScore = []        # 평균들
gradScore = []       # 등급들
stuIdx = []          # 학생의 인덱스 (학번) <-> 회원의 sns(번호들)에 연결

# 게시판에 대한 리스트
board_no = [] # 게시물의 번호
board_title = [] # 게시물의 제목
board_content = [] # 게시물의 내용
board_writer = [] # 게시물의 작성자 <-> 회원의 sns으로 이동

# 메뉴 구성
mainMenu = """ 
==============================
Mbc 아카데미 LMS에 오신걸 환영합니다.

1. 로그인(회원가입)
2. 성적관리
3. 게시판     
4. 관리자 메뉴
5. 프로그램 종료

"""

memberMenu = """
------------------------------
회원관리 메뉴입니다.

1.로그인
2.회원가입
3.뒤로가기

"""

scoreMenu = """
------------------------------
성적관리 메뉴입니다.

1. 성적 입력 (교수전용)
2. 성적 보기 (개인용)
3. 뒤로가기
4. 성적관리 메뉴 종료
"""

boardMenu = """
-----------------------------
회원제 게시판입니다.

1. 글쓰기
2. 글목록
3. 뒤로가기

"""

adminMenu = """
-----------------------------
관리자 메뉴

1.회원목록
2.회원강제삭제
3.뒤로가기
"""
#===========================
#메인루프
#===========================
while run:
    print(mainMenu)
    select=input(">>>")

    #===========================
    #1. 로그인/회원가입
    #===========================
    if select == "1":
        subRun= True
        while subRun:
            print(memberMenu)
            sub= input(">>>")

            #----------로그인------
            if sub -- "1":
                uid = input("ID")




# 주 실행문 구현
while run:
    print("memberMenu") #메인메뉴 출력용
    select = input(">>>") # 사용자가 주메뉴선택 값을 select 넣는다.

    if select == "1":
        print("로그인(회원가입) 메뉴로 진입합니다.")

        subRun = True
        while subRun: #부메뉴 반복용
            print(memberMenu) # 회원관리 메뉴가 출력

            subSelect = input(">>>") # 회원 부메뉴 선택값을 subSelect에 넣음

            if select =="1":
                print("로그인 메뉴로 진입합니다.")

            elif select == "2":
                print("회원가입 메뉴로 진입합니다.")
                sn= input("회원 번호를 입력하세요: ")
                id= input("아이디를 입력하세요: ")
                pw= input("비밀번호를 입력하세요: ")
                group= input("회원등급을 가입합니다: ")
                print(f"회원번호:{sn},아이디:{id},비밀번호:{pw},회원등급:{group}")

                if input("저장하려면 y: ") == "y":
                    sns.append(sn)
                    ids.append(id)
                    pws.append(pw)
                    group.append(group)
            elif select == "3":
                print("회원 수정 메뉴로 진입합니다.")
                sn=input("수정할 회원번호: ")

                if sn in sns:
                    print("회원번호가 있습니다.")
                idx= sns.index(sn)
                print(f"아이디:{ids[idx]},비밀번호{pws[idx]},회원등급{group[idx]}")

                ids= input("수정할 아이디: ")
                pws= input("수정할 비밀번호: ")
                group= input("수정할 회원등급: ")

            elif select == "4":
                print("회원 탈퇴 메뉴로 진입합니다.")
                sn=input("탈퇴할 회원번호: ")

                if sn in sns:
                    stuIdx= sns.index(sn)
                    print(f"{ids[stuIdx]}회원의 정보를 탈퇴합니다.")

                    if input("정말 탈퇴할까요?(y):") == "y":
                        sns.remove(sn)
                        ids.remove(sn)
                        pws.remove(sn)
                        group.remove(sn)
                        print("삭제완료!")
                    else:
                        print("해당 회원이 없습니다.")

            elif select == "5":
                print("회원 관리 메뉴를 종료 합니다.")
                subRun = False #회원 while 종료

            else: #1,2,3,4,5,6 말고 다른 키를 넣은 경우
                print("잘못된 메뉴를 선택하였습니다.")


while run:
    print("scoreMenu")
    select = input(">>>")

    if select == "1":
        print("성적을 입력합니다.:")

        admin = True

        if admin:
            print("성적을 입력합니다.")

        else:
            print("성적을 입력할 권한이 없습니다.")

        sn=input("회원번호를 입력하세요: ")
        stu=input("학생의 이름을 입력하세요: ")
        pythonScore=input("파이썬 점수를 입력하세요: ")
        dataBaseScore=input("데이터베이스 점수를 입력하세요: ")

    if select == "2":
        print("성적을 조회합니다. :")

        stu = True

        if stu:
            print("성적을 조회합니다.")

        else:
            print("성적을 조회할 수 업습니다.")

        sn = input("회원번호를 입력하세요: ")
        stu = input("학생의 이름을 입력하세요: ")
        idx = sn.index(sn)
        stuIdx = stu.index(stu)


    if select == "3":
        print("관리자 인가요? (True/False)")
        admin= True
        stu = False
        if admin:
            print("성적을 수정합니다.")
        elif stu:
            print("성적을 수정할수 없습니다.")
        else:
            print("들어갈 권한이 없습니다.")

        sn= input("수정할 회원번호: ")

        if sn in sns:
            print("회원번호가 있습니다.")
            idx= sns.index(sn)
            print(f"학생이름:{stu[idx]},파이썬:{pythonScore[idx]},데이터 베이스:{dataBaseScore[idx]},프론트:{wwwScore[idx]} ")

            pythonScore=int(input("수정할 파이썬 점수: "))
            dataBaseScore=int(input("수정할 데이터베이스 점수: "))
            wwwScore=int(input("수정할 프론드 점수: "))

    if select == "4":
        print("성적을 백업합니다: ")

    if select =="5":
        print("학습현황을 확인합니다: ")
        sn = input("회원번호를 입력하세요: ")
        stu = input("학생의 이름을 입력하세요: ")
        idx = sn.index(sn)
        stuIdx = stu.index(stu)


    if select =="6":
        print("성적관리 메뉴를 종료합니다.")
    subRun = False

else:
    print("잘못 입력하였습니다.")

while run:
    print("boardMenu")
    select = input(">>>")

    if select == "1":
        print("자료실에 들어갑니다.")
        bno= int(input("자료실 번호: "))
        if bno in board_no:
            print("자료를 찾았습니다.")
        idx= board_no.index(bno)


    if select =="2":
        print("자유게시판에 들어갑니다.")
        print("''''''''''''''''''''")
        print("[자유게시판]")
        bno = int(input("자유게시판 번호:"))
        if bno in board_no:
            print("자료를 찾았습니다.")
        idx= board_no.index(bno)

    if select =="3":
        print("공지사항에 들어갑니다.")
        print("''''''''''''''''''''")
        print("[공지사항]")
        bno = int(input("자유게시판 번호:"))
        if bno in board_no:
            print("자료를 찾았습니다.")
        idx = board_no.index(bno)

    if select =="4":
        print("상담 및 학습문의에 들어갑니다.")
        print("''''''''''''''''''''")
        print("[상담 및 학습문의]")
        bno = int(input("자유게시판 번호:"))
        if bno in board_no:
            print("자료를 찾았습니다.")
        idx = board_no.index(bno)

    if select =="5":
        print("문의게시판으로 들어갑니다.")
        print("''''''''''''''''''''")
        print("[문의게시판]")
        bno = int(input("자유게시판 번호:"))
        if bno in board_no:
            print("자료를 찾았습니다.")
        idx = board_no.index(bno)

    if select =="6":
        print("상담게시판으로 들어갑니다.")
        print("''''''''''''''''''''")
        print("[상담게시판]")
        bno = int(input("자유게시판 번호:"))
        if bno in board_no:
            print("자료를 찾았습니다.")
        idx = board_no.index(bno)


    if select =="7":
        print("과제제출란으로 들어갑니다.")
        print("''''''''''''''''''''")
        print("[과제제출란]")
        bno = int(input("자유게시판 번호:"))
        if bno in board_no:
            print("자료를 찾았습니다.")
        idx = board_no.index(bno)

else:
        print("잘못 입력하였습니다.")

















