class Hesaplama:
    def karbon_hesaplama(self, AD, ID_M):
        EF = 0
        if ID_M == 1:
            EF = 5
        elif ID_M == 2:
            EF = 30
        elif ID_M == 3:
            EF = 9.5  
        elif ID_M == 4:
            EF = 3
        elif ID_M == 5:
            EF = 3.80
        elif ID_M == 6:
            EF = 5.5  
        elif ID_M == 7:
            EF = 3.24
        elif ID_M == 8:
            EF = 2.8
        elif ID_M == 9:
            EF = 1.7 
        elif ID_M == 10:
            EF = 9
        elif ID_M == 11:
            EF = 2.2
        CF = AD * EF
        return CF
    
    def su_hesapla(self, AD, ID_M):
        EF = 0
        if ID_M == 1:
            EF = 210
        elif ID_M == 2:
            EF = 15000
        elif ID_M == 3:
            EF = 1500
        elif ID_M == 4:
            EF = 4770
        elif ID_M == 5:
            EF = 214
        elif ID_M == 6:
            EF = 500 
        elif ID_M == 7:
            EF = 8002
        elif ID_M == 8:
            EF = 62
        elif ID_M == 9:
            EF = 43 
        elif ID_M == 10:
            EF = 640
        elif ID_M == 11:
            EF = 125
        WF = AD * EF
        return WF
