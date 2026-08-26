
def missing_card(cards):
    cards_list=cards.split(" ")

    color=["S","H","D","C"]
    value=["2","3","4","5","6","7","8","9","10","J","Q","K","A"]    
    for c in color:
        for v in value:
            card_to_test=c+v
            if not card_to_test in cards_list:
                return("%s" %card_to_test)

print(missing_card('C4 D5 H5 HK D9 CA DQ C5 C6 C10 SK D2 H7 CK D10 C8 S7 DA D7 C2 SJ H3 H10 SA SQ HJ H4 D6 D3 C3 HA S8 HQ C7 S5 S10 CJ D8 H2 CQ S4 S6 DJ H9 D4 H6 S2 C9 S3 S9 DK'))