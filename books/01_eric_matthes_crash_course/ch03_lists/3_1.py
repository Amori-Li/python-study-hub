# Упражнения главы 3
names = ['Ivan', 'Kostya', 'Misha']
message = "My friends: " + names[2] + ", " + names[0] + " and " +  names[1]
print(names[0], names[1], names[2])
print(message)
print("\n")
transport = ['Honda', 'Audi', 'Ferrari', 'Lamborgini']
print("Я бы хотел купить " + transport[1])
print("Я бы хотел покататься " + transport[3])
print("Мне очень нравится " + transport[2])
print("Очень хороший автомобиль " + transport[0])

# Замена элементов в списке
motocycles = ['honda', 'yamaha', 'suzuki']
print(motocycles)
motocycles[0] = 'ducati'
print(motocycles)
motocycles.append('dulati')
print(motocycles)

# Добавление элементов в список
motocycles = []
motocycles.append('honda')
motocycles.append('yamaha')
motocycles.append('suzuki')
print(motocycles)

# Вставка элементов в список
motocycles = ['honda', 'yamaha', 'suzuki']
motocycles.insert(0, 'ducati')
print(motocycles)

# Удаление элементов из списка
motocycles = ['honda','yamaha', 'suzuki']
del motocycles[0]
print (motocycles)

del motocycles[1]
print(motocycles)

#Удаление элементов из списка с помощью pop()
print("\nУдаление элементов из списка с помощью pop()")
motocycles = ['honda','yamaha', 'suzuki']
print(motocycles)

popped_motocycles = motocycles.pop()
print (motocycles)
print(popped_motocycles)

motocycles = ['honda','yamaha', 'suzuki']
last_owned = motocycles.pop()
print("Последний мотоцикл был куплен " + last_owned.title() + ".")

motocycles = ['honda','yamaha', 'suzuki']
first_owned = motocycles.pop(0)
print("Первый мотоцикл куплен " + first_owned.title())

##Удаление элементов из списка с помощью remove без указания индекса
motocycles = ['honda', 'suzuki', 'ducati', 'yamaha']
motocycles.remove('ducati')
print(motocycles)

#Удаление с помощью remove, но выводит причину

motocycles = ['honda','yamaha','suzuki','ducati']
too_expensive = 'ducati'
motocycles.remove(too_expensive)
print(motocycles)
print("\nA " + too_expensive.title() + " is too expensive for me.")

