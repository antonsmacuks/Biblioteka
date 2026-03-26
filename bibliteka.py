class Gramata:
    nosaukums = None
    autors = None
    izdosanasGads = None
    pieejamiba = None

    def printData(self):
        if self.pieejamiba == 1:
            p = "pieejama"
        else:
            p = "nav pieejama"
        print("Nosaukums - ",self.nosaukums, ", autors -", self.autors,"izdosanas gads -",self.izdosanasGads,p)
class Bilioteka:
    gramatasSaraksts = []

    def set_gramata(self, gramatasSaraksts):

        gr = {}
        gr['nosaukiums'] = gramatasSaraksts.nosaukums
        gr['autors'] = gramatasSaraksts.autors
        gr['izdosanasGads'] = gramatasSaraksts.izdosanasGads
        gr['pieejamiba'] = gramatasSaraksts.pieejamiba

        self.gramatasSaraksts.append(gr)
        print(self.gramatasSaraksts)


    def del_gramata(self, autors):
        print(autors)
        # print(self.gramatasSaraksts)
        for sar, g in enumerate(self.gramatasSaraksts):
            print(g)
            if g['autors'] == autors:
                del self.gramatasSaraksts[sar]
                # self.gramatasSaraksts.remove(sar)
            # print(sar)

gramata1 = Gramata()
gramata1.nosaukums = "Dienasgramata"
gramata1.autors = "Anna Liepina"
gramata1.izdosanasGads = 2025
gramata1.pieejamiba = 1

gramata1.printData()

biblioteka1 = Bilioteka()
biblioteka1.set_gramata(gramata1)

# print(biblioteka1.gramatasSaraksts)

biblioteka1.del_gramata(gramata1.autors)

print(biblioteka1.gramatasSaraksts)