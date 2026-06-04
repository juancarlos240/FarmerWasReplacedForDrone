trees_coords = [(7,5),(11,5)]

print(len(trees_coords))
for i in range(len(trees_coords)):
	origen_tupla = (get_pos_x(), get_pos_y())
	origen_list = [origen_tupla]
	x = origen_list[0][0] 
	y = origen_list[0][1] 

	destino_x = trees_coords[i][0] - x
	destino_y = trees_coords[i][1] - y
	movimientos = abs(destino_x) + abs(destino_y)
	for j in range(abs(destino_x)):
		if destino_x < 0 :
			move(West)
		else:
			move(East)
	for l in range(abs(destino_y)):
		if destino_y < 0 :
			move(South)
		else:
			move(North) 
	