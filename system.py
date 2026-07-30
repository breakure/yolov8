class managesystem:
    def __init__(self) -> None:
        self.total = {}

    def add(self,name:str, score:list[int]):
        self.total.update({name:score})

    def edit(self,name:str, score:list[int]):
        self.total[name] = score

    def delete(self,name:str):
        self.total.pop(name)

    def show(self,name:str):
        print(self.total[name])

    def show_all(self):
        print(self.total)

