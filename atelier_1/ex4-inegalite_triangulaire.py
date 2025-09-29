def verif_ineg_trian(a:float, b:float, c:float)-> bool:
    return (
            a > 0 and b > 0 and c > 0 and
            a < b + c and
            b < a + c and
            c < a + b
        )   