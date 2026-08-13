#103PY
class Bike:
    company='bikey'
    def __init__(self, bike, saleprice, description, cost, condition,solds):
        self.bike = bike
        self.saleprice= saleprice
        self.description= description
        self.cost=cost
        self.condition=condition
        self.solds=solds
    def sold(self):
        if self.bike['sold'] ==True:
            print('bike was sold')
        else:
            self.bike['saleprice']= self.saleprice
        
    def sell(self):
        self.bike['sold']= True
    def creat(self):
        return{
            'description':self.description,
            'cost':self.cost,
            'saleprice':self.saleprice,
            'condition':self.condition,
            'sold':False
        }
    
bike1= Bike('orange',350,'two whield',175,'new',True)
bike1.disscount= '23%'
print(dir(bike1))
del bike1.solds
print(dir(bike1))
print(bike1.company)
bike2=Bike
bike2.sell
bike2.creat
  