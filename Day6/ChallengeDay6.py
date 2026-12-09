# Your goal is to figure out what this code does!
import numpy as np

names = ['Ada Lovelace' , 'Alan Turing' , 'Grace Hopper' , 'Katherine Johnson' , 'Guido van Rossum' , 'Margaret Hamilton' , 'Tim Berners-Lee' , 'Dorothy Vaughan' , 'Linus Torvalds' , 'Mary Jackson' , 'Dennis Ritchie' , 'Barbara Liskov' , 'Ken Thompson' , 'Radia Perlman' , 'Donald Knuth' , 'Annie Easley' , 'Edsger Dijkstra' , 'Hedy Lamarr' , 'John Backus' , 'Jean Bartik' , 'Alan Kay' , 'Frances Allen' , 'Brian Kernighan' , 'Sophie Wilson'
]

num_g = int(len(names)/2)
new_g = []

for i in range(num_g):
    n1 = names.pop()
    num = np.random.randint(len(names))
    n2 = names.pop(num)
    new_g.append([n1,n2])

if len(names) != 0:
    new_g[-1].append(names.pop())

for i, g in enumerate(new_g):
    print(f"Number {i+1} is {g}")


