#메뉴구현
run = True
login_user = None

menu="""
===============================
mbc 아카데미 회원 프로그램
===============================
1.회원가입
2.로그인
3.회원보기
4.내 정보 수정
5.프로그램 종료
"""

sns=[1,2]
ids=["kkw","khj"]
pws=["1234","6789"]
names=["관리자","이호정"]
emails=["adhd@mbc.com","ajaj@mbc.com"]
admins=[True,False]

# while run:
#     print(menu)
#     select = input("숫자 1~5까지 입력하세요: ")
#     if select == "1":
#         print("회원가입 메뉴에 진입하겠습니다.")
#         sn = input("사번을 입력하세요: ")
#         id = input("아이디를 입력하세요: ")
#         pw = input ("비밀번호를 입력하세요: ")
#         name = input("이름을 입력하세요: ")
#         email = input("이메일 주소를 입력하세요: ")
#         admin = False
#         print("입력된 값을 확인하시고 y를 누르면 가입됩니다.")
#         print("이름: "+ name)
#         print("id:" + id)
#         print("pw:"+ pw)
#         if input("y/n:")=="y":
#             sns.append(sn)
#             ids.append(id)
#             pws.append(pw)
#             names.append(name)
#             emails.append(email)
#             admins.append(admin)
#             print("입력이 완료되었습니다")
#         else:
#             print("처음부터 다시 진행하세요")
#     elif select =="2":
#         print("로그인 메뉴에 진입하셨습니다")
#
#     elif select == "3":
#         print("회원 정보 보기에 진입하셨습니다")
#
#     elif select =="4":
#         print("내 정보 수정 페이지에 있습니다")
#
#     elif select == "5":
#         print("회원가입 프로그램이 종료됩니다")
#         run = False
#     else:
#         print("1~5사이의 값을 입력하세요")

while run:
    print(menu)
    select = input ("1~5 숫자를 입력하세요 :")
    #==========================================
    #1. 회원가입
    # ==========================================
    if select == "1":
        print("회원가입 메뉴")

        sn = input("사번: ")
        id = input("아이디:")

    if id in ids:
        print("이미 존재하는 아이디입니다.")
        continue

    pw = input("비밀번호")
    name = input("이름: ")
    email = input("이메일:")

    print("\n입력정보 확인")
    print(f"이름 : {name}")
    print(f"아이디 : {id}")
    print("이메일 : {email}")

    if input("가입하시겠습니까? (y/n) :") == "y":
        sns.append(sn)
        ids.append(id)
        passwords.append(pw)
        names.append(name)
        emails.append(email)
        admins.append(False)
        print("회원가입 완료")
    else:
        print("회원가입 취소")

    #===============================
    #2. 로그인
    #===============================
    elif select == "2":
         print("로그인 메뉴")

         id = input("아이디 :")
         pw = input("비밀번호: ")

         if id in ids:
             idx = ids.index(id)
             if passwords[idx] == pw:
                 login_user = idx
                 print(f"{names[idx]}님 로그인 성공")

                 if admins[idx]:
                     print("관리자 계정입니다.")
                 else:
                     print("일반 회원계정입니다.")
             else:
                 print("비밀번호가 틀렸습니다.")
         else:
             print("존재하지 않는 아이디입니다")
#===============================
#3. 회원보기
#===============================
elif select == "3":
  if login_user is None:
      print("로그인 후 이용 가능합니다.")
      continue






