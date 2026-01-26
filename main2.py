# 에이블리 회원 등록 로그인
# 상품 리스트 만들기 카테고리: 여러 옷 브랜드, 화장품, 식품
# 상품 자세히 보기
# 상품 수정
# 장바구니 혹은 바로 결제
# 상품 품절 / 장바구니에서 삭제
# 결제시 카드, 상품권
# 주소 작성
# run = True
# session = None
#
# #====================================================
# #회원 데이터
# #====================================================
# sns = [1]
# ids = ["admin"]
# pws = ["1234"]
# groups = ["seller", "customer"]
#
# #====================================================
# # 상품 데이터
# #====================================================
# cloth = []
# cosmetic = []
# food = []
#
# #====================================================
# # 장바구니 데이터
# #====================================================
# basket_put = []
# basket_delete = []
# basket_pay= []
# basket_address = []
#
# #====================================================
# #메뉴
# #====================================================
# mainMenu = """
# =====================================================
# 에이블리
#
# 1.로그인 / 회원가입
# 2.의류
# 3.화장품
# 4.음식
# 5.마이페이지
# 6.프로그램종료
#
# """
# memberMenu = """
# ----------------------------------------------------
# 회원관리 메뉴
#
# 1.로그인
# 2.회원가입
# 3.뒤로가기
# """
#
# clothMenu = """
# ----------------------------------------------------
# 의류 메뉴
#
# 1.의류 브랜드 목록
# 2.상품 자세히 보기
# 3.구매하기 혹은 찜하기
# 4.뒤로가기
#
# """
#
# cosmeticMenu = """
# ----------------------------------------------------
# 화장품 메뉴
# 1.화장품 브랜드 목록
# 2.상품 자세히 보기
# 3.구매하기 혹은 찜하기
# 4.뒤로가기
#
# """
# foodMenu = """
# ----------------------------------------------------
#  음식 메뉴
#
# 1.음식 브랜드 목록
# 2.상품 자세히 보기
# 2.구매하기 혹은 찜하기
# 3.뒤로가기
#
# """
# pageMenu = """
# ----------------------------------------------------
# 마이 페이지 메뉴
#
# 1.장바구니 상품 확인
# 2.주소 작성
# 3.결제수단 선택
# 4.뒤로가기
#
# """
#
# #====================================================
# #메인 루프
# #====================================================
# while run:
#     print(mainMenu)
#     select = input("1~6숫자를 입력하세요: ")
#     # ====================================================
#     # 1.로그인/ 회원가입
#     # ====================================================
#     if select == "1":
#         subRun = True
#         while subRun:
#             print(memberMenu)
#             sub = input(">>>")
#         # ----------------로그인----------------------
#         if sub == "1":
#             uid = input("ID: ")
#             upw = input("PW: ")
#             if uid in ids:
#                 idx = ids.index(uid)
#                 if pws[idx] == upw:
#                     session = idx
#                     print(f"로그인 성공/ 권한: {groups[idx]}")
#                     subRun = False
#                 else:
#                     print("존재하지 않는 ID")
#         # ----------------회원가입----------------------
#         elif select == "2":
#             print("[회원가입]")
#             uid = input("새 ID: ")
#             if uid in ids:
#                 print("이미 존재하는 Id")
#                 continue
#
#             upw = input("PW: ")
#         # ----------------ROLE분기----------------------
#         if session is None:
#             print("회원 유형 선택")
#             print("1. 판매자")
#             print("2. 소비자")
#
#             r = input("선택: ")
#             if r == "1":
#                 role = "seller"
#             elif r == "2":
#                 role = "customer"
#             else:
#                 print("잘못된 선택")
#                 continue
#
#         sns.append(len(sns) + 1)
#         ids.append(uid)
#         pws.append(upw)
#         groups.append(role)
#
#         print(f"회원가입 완료(권한 :{role})")
#
#     else:
#         subRun = False
#
#     # ====================================================
#     # 2. 의류
#     # ====================================================
#     if select == "2":
#       subRun = True
#     while subRun:
#         print(clothMenu)
#         sub = input(">>>")
#         if sub == "1":
#             # 의류 브랜드 목록 및 선택
#             cloths= ['a','b','c','d','e']
#             for i,cloths in enumerate(cloths):
#                 print(f"{i}: {cloth}")
#             choice = int(input("선택하기: "))
#             selected = cloths[choice]
#             print("선택한 상품: ", selected)
#
#         elif sub == "2":
#             #의류 구매 및 찜하기
#             buy = []
#             choice = int(input("구매할 상품 번호를 입력하세요: "))
#             if 1 < -choice < - len(cloths):
#                 buy.append(cloths[choice - 1])
#                 print(f"{cloths[choice - 1]} 구매완료!")
#             else:
#                 print("잘못된 번호입니다.")
#
#             for cloth in cloths:
#                 if cloth in ['a','b','c','d','e']:
#                     print("구매하기: ", cloth)
#                 else:
#                     print("잘못 입력하였습니다.")
#
#             wishlist = []
#             choice = int(input("찜할 상품 번호를 입력하세요: "))
#             if 1 < - choice < -len(cloths):
#                 wishlist.append(cloths[choice - 1])
#                 print(f"{cloths[choice - 1]} 찜 완료")
#             else:
#                 print("잘못된 번호입니다.")

# products = ["a","b","c"]
# buy = []
# wishlist =[]
# print("상품목록")
# for i, p in enumerate(products, start = 1):
#     print(f"{i}. {p}")
# menu = input("1. 구매 / 2. 찜:")
# choice = int(input("상품 번호 선택:"))
# if 1 <- choice <-len(products):
#     if menu == "1":
#         buy.append(products[choice-1])
#         print("구매 완료")
#     elif menu == "2":
#         zzim.append(products[choice-1])
#         print("찜 완료")
#     else:
#         print("잘못된 메뉴입니다.")
# else:
#     print("없는 상품입니다.")
#         elif sub == "3":
#             if session is None:
#                 print("로그인이 필요합니다.")
#                 continue
#             subRun = True
#             while subRun:
#                     print(pageMenu)
#                     sub = input(">>>")
#
#             if sub == "1":
#                 print("장바구니 상품을 확인합니다.")
#                 if basket_put == []:
#             # elif sub == "2":
            #     print("배송할 주소를 입력하세요. ")
            #     if basket_address == []:

    #         elif sub == "3":
    #             print("장바구니에 있는 상품을 삭제합니다.")
    #             if basket_delete == []:
    #                 basket = ['a','b','c']
    #                 while True:
    #                     print("\n장바구니: ", basket)
    #                     choice = input ("삭제 할 상품명(q 입력시 종료):")
    #                     if choice == "q":
    #                         break
    #                     if choice in basket:
    #                         basket.remove(choice)
    #                         print("삭제됨")
    #                     else:
    #                         print("없는 상품")
    #
    #         elif sub == "4":
    #             print("결제방식을 선택해주세요.")
    #                 subRun = True
    #                 while subRun:
    #                     print(pageMenu)
    #                     sub = input(">>>")
    #                 buy = ['카드','현금','계좌이체']
    #                 for i, buy in enumerate(buy):
    #                     print(f"{i}: {buy}")
    #                 choice = int(input("결제방식을 선택하였습니다 :"))
    #
    #                 selected = buy[choice]
    #                 print("결제수단 :", selected)
    #
    #             else:
    #                 print("잘못 입력하였습니다.")
    #         else:
    #             subRun = False
    #
    # # ====================================================
    # # 3. 화장품
    # # ====================================================
    # elif select == "3":
    #     subRun = True
    #     while subRun:
    #         print(cosmeticMenu)
    #         sub = input(">>>")
    #         if sub == "1":
    #             cosmetics= ['A','B','C','D','E']
    #             for i, cosmetics in enumerate(cosmetics):
    #                 print(f"{i}: {cosmetic}")
    #             choice = int(input("선택하기: "))
    #             selected = cosmetic[choice]
    #             print("선택한 상품: ", selected)
    #
    #         buy = []
    #         choice = int(input("구매할 상품 번호를 입력하세요: "))
    #         if 1 < -choice < - len(cosmetic):
    #             buy.append(cosmetic[choice - 1])
    #             print(f"{cosmetic[choice - 1]} 구매완료!")
    #         else:
    #             print("잘못된 번호입니다.")
    #
    #         wishlist = []
    #         choice = int(input("찜할 상품 번호를 입력하세요: "))
    #         if 1 < - choice < -len(cosmetic):
    #             wishlist.append(cosmetic[choice - 1])
    #             print(f"{cosmetic[choice - 1]} 찜 완료")
    #         else:
    #             print("잘못된 번호입니다.")
    #
    #             elif sub == "3":
    #             if session is None:
    #                 print("로그인이 필요합니다.")
    #             continue
    #         subRun = True
    #         while subRun:
    #             print(pageMenu)
    #             sub = input(">>>")
    #
    #             elif sub == "4":
    #             if session is None:
    #                 print("결제방식을 선택해주세요.")
    #             subRun = True
    #             while subRun:
    #                 print(pageMenu)
    #                 sub = input(">>>")
    #             buy = ['카드', '현금', '계좌이체']
    #             for i, buy in enumerate(buy):
    #                 print(f"{i}: {buy}")
    #             choice = int(input("결제방식을 선택하였습니다 :"))
    #
    #             selected = buy[choice]
    #             print("결제수단 :", selected)
    #
    #     else:
    #         subRun = False
    #
    # # ====================================================
    # # 4. 음식
    # # ====================================================
    # if select == "4":
    #     subRun = True
    #     while subRun:
    #         print(foodMenu)
    #         sub = input(">>>")
    #         if sub == "1":
    #             foods= ['f','g','h','i','j']
    #             for i, foods in enumerate(foods):
    #                 print(f"{i}: {food}")
    #             choice = int(input("선택하기: "))
    #             selected = foods[choice]
    #             print("선택한 상품: ", selected)
    #
    #             buy = []
    #             choice = int(input("구매할 상품 번호를 입력하세요: "))
    #             if 1 < -choice < - len(foods):
    #                 buy.append(foods[choice - 1])
    #                 print(f"{foods[choice - 1]} 구매완료!")
    #             else:
    #                 print("잘못된 번호입니다.")
    #
    #             wishlist = []
    #             choice = int(input("찜할 상품 번호를 입력하세요: "))
    #             if 1 < - choice < -len(foods):
    #                 wishlist.append(foods[choice - 1])
    #                 print(f"{foods[choice - 1]} 찜 완료")
    #             else:
    #                 print("잘못된 번호입니다.")
    #
    #         elif sub == "2":
    #             if session is None:
    #                 print("로그인이 필요합니다.")
    #                 continue
    #             subRun = True
    #             while subRun:
    #                 print(pageMenu)
    #                 sub = input(">>>")
    #
    #         elif sub == "3":
    #             print("결제방식을 선택해주세요.")
    #
    #             buy = ['카드', '현금', '계좌이체']
    #             for i, buy in enumerate(buy):
    #                 print(f"{i}: {buy}")
    #             choice = int(input("결제방식을 선택하였습니다 :"))
    #
    #             selected = buy[choice]
    #             print("결제수단 :", selected)
    #
    #         else:
    #             subRun = False
    #
    # # ====================================================
    # # 5. 마이페이지
    # # =====================================================
    #     elif select == "5":
    #     subRun = True
    #     while subRun:
    #         print("마이페이지에 오신걸 환영합니다.")
    #         sub = input(">>>")
    #         if sub == "1":
    #             print("장바구니에 담은 상품들을 확인합니다.")
    #
    #         elif sub == "2":
    #             print("결제방식을 선택해주세요.")
    #
    #             buy = ['카드', '현금', '계좌이체']
    #             for i, buy in enumerate(buy):
    #                 print(f"{i}: {buy}")
    #             choice = int(input("결제방식을 선택하였습니다 :"))
    #
    #             selected = buy[choice]
    #             print("결제수단 :", selected)
    #
    #     else:
    #         subRun = False
    # # ====================================================
    # # 6. 종료
    # # =====================================================
    # elif select == "6":
    # print("이용해주셔서 감사합니다.")
    #
    # else:
    # print("다른 버튼을 눌렀습니다.")

























