#n_type = Entities.Grass
#n_type = Entities.Tree
#n_type = Entities.Pumpkin  
n_type = Entities.Carrot  
#n_type = Entities.Bush
#n_type = Entities.Dead_Pumpkin    
#n_type = Entities.Hedge
#n_type = Entities.Treasure
#n_type = Entities.Cactus    
size = 100000 #get_world_size() 
isFertilizer = False
for i in range(size):
	for j in range(get_world_size()):
		if can_harvest():
			harvest()
		else :
			if isFertilizer:
				use_item(Items.Fertilizer)
				
				use_item(Items.Weird_Substance)
		if n_type == Entities.Carrot:
			if get_ground_type() == Grounds.Grassland:
				till() #to init carots
		plant(n_type)
		if isFertilizer:
				use_item(Items.Fertilizer)
				
				use_item(Items.Weird_Substance)
		move(East)
	move(North)
