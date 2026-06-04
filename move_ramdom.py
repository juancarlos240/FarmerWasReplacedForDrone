coordenadas = [North,South,East,West]

def random_elem(list):
	index = random() * len(list) // 1
	return list[index]
	
for i in range(20):
	move(random_elem(coordenadas))