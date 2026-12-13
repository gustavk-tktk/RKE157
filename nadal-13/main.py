from animal import Animal, Cat, Dog

my_cat = Cat("Karamell")
my_dog = Dog("Rex")

neighbours_dog = Dog("Frank")
neighbours_cat = Cat("Liisu")

my_cat.cat_sees(neighbours_dog)
my_cat.cat_sees(neighbours_cat)

my_dog.dog_sees(my_cat)
my_dog.dog_sees(neighbours_dog)