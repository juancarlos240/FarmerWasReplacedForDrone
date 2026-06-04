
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
		
def plant_tree():
	if get_pos_y() % 2 == 0:
		if get_pos_x() % 2 == 0:
			plant(Entities.Tree)
	else:
		if get_pos_y() % 2 != 0:
			if get_pos_x() % 2 != 0:
				plant(Entities.Tree)
		
def main():
	for i in range(8):
		for j in range(8):
			plant_trees()
			move(East)
		move(North)
		for l in range(get_world_size() / 2):
			move(West)


		
		
		