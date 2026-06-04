
def plant_trees():
	
		ready_plant = check_harvest()
		
		if ready_plant:
			plant_tree()
			
def check_harvest():
	if can_harvest():
		harvest()
		return True
	else :
		if get_water() < 0.5:
			use_item(Items.Water)
		return False
		
def plant_tree(trees_coords):
	if get_pos_y() % 2 == 0:
		if get_pos_x() % 2 == 0:
			plant(Entities.Tree)
			trees_coords.append((get_pos_x(), get_pos_y()))
			
	else:
		if get_pos_y() % 2 != 0:
			if get_pos_x() % 2 != 0:
				plant(Entities.Tree)
				trees_coords.append((get_pos_x(), get_pos_y()))

		
def main():
	trees_coords = []
	
	for i in range(8):
		for j in range(8):
			plant_tree(trees_coords)
			move(East)
		move(North)
		for l in range(get_world_size() / 2):
			move(West)
	return trees_coords


		
		
		