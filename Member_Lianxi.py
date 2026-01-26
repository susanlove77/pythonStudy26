# c -> 회원 가입
# r-> 회원 로그인
# r -> 회원 보기
# u -> 내 정보 수정
# d -> 프로그램 종료

run = True

menu = """
=============================
mbc 아카데미 회원관리 프로그램
=============================
1. 회원가입
2. 로그인
3. 회원 보기
4. 내 정보 수정
5. 종료
"""

sns = [1,2]
ids = ["kkw","cjh"]
passwords = ["1234","4444"]
names = ["관리자","조정화"]
emails= ["kkw@mbc","cjh@mbc"]
admins = [True,False]

while run:
    print(menu)
    select = input("숫자 1~5 중 선택하세요")

    if select == "1":
        print("회원가입 메뉴")

        sn = input("사번: ")
        id = input("아이디: ")

        if id in ids:
            print("이미 존재하는 아이디입니다")
            continue
        pw = input("비밀번호: ")
        name = input("이름: ")
        email = input("이메일: ")

        print("\n 입력 정보 확인")
        print(f"이름 :{names}")
        print(f"아이디 : {ids}")
        print(f"이메일 : {emails}")

        if input("회원가입 하사겠습니까?(y/n): ") == "y":
            sns.append(sn)
            ids.append(id)
            passwords.append(pw)
            names.append(name)
            emails.append(email)
            admins.append(False)
            print("회원가입 완료")
        else:
            print("회원가입 취소")

    elif select == "2":
        print("로그인 메뉴")

        id = input("아이디: ")
        pw = input("비밀번호: ")

        if id in ids:
            idx = ids.index(id)
            if passwords[idx] == pw:
                login_user = idx
                print(f"{names[idx]}님 로그인 성공")
                if admins[idx]:
                    print("관리자 계정입니다")
                else:
                    print("일반회원 계정입니다")
            else:
                print("비밀번호를 잘못 입력")
        else:
            print("존재하지 않는 아이디")

    elif select == "3":
        if login_user is None:
            print("로그인 후 이용가능합니다")
        if admins[login_user]:
            print("\n 회원 전체 목록")
            for i in range(len(ids)):
                print(f"{i+1}. {names[i]} | {ids[i]} | {emails[i]} | 관리자: {admins[i]}")
        else:
            print("\n 내 정보")
            print(f"이름 : {names[login_user]} 입니다")

    elif select == "4":
        if login_user is None:
            print("로그인 후 이용가능합니다")

            print("\n 내 정보 수정")
            print("1. 이름 변경")
            print("2. 비밀번호 변경")
            print("3. 이메일 변경")
            choice = input("선택: ")


            if choice == "1":
                names[login_user]= input("수정할 이름: ")
                print("이름 변경완료"+names[login_user])

            elif choice == "2":
                passwords[login_user] = input("수정할 비밀번호: ")
                print("비밀번호 변경완료" + passwords[login_user])

            elif choice == "3":
                emails[login_user] = input("수정할 아이디: ")
                print("아이디 변경완료" + emails[login_user])

            else:
                print("잘못된 선택")

    elif select == "5":
        print("프로그램 종료")
        run = False

    else:
        print("숫자 1~5중에서 골라주세요")
