class Item:
    def __init__(self, item_id, length, width, height, weight, destination, color):
        self.item_id = item_id    
        self.length = length      
        self.width = width        
        self.height = height      
        self.weight = weight      
        self.destination = destination  
        self.color = color  
        self.x, self.y, self.z = 0, 0, 0

    def get_volume(self):
        return self.length * self.width * self.height

class Container:
    def __init__(self, length, width, height, max_weight):
        self.length = length          
        self.width = width            
        self.height = height          
        self.max_weight = max_weight  
        self.loaded_items = []        

def run_loading_algorithm():
    """백엔드 최적화 및 Extreme Point 적재 연산을 수행하는 핵심 함수"""
    my_container = Container(length=5898, width=2352, height=2393, max_weight=28000)
    
    waiting_list = [
        Item("BOX-A", 1500, 1200, 1000, 500, 1, "royalblue"),
        Item("BOX-C", 1000, 1000, 800, 1200, 1, "forestgreen"),
        Item("BOX-B", 2000, 1500, 1200, 50, 2, "darkorange"),
        Item("BOX-D", 1800, 1200, 1100, 800, 2, "crimson")
    ]

    # 3중 조건 정렬 (목적지 역순 -> 무게 내림차순 -> 부피 내림차순)
    waiting_list.sort(key=lambda box: (-box.destination, -box.weight, -box.get_volume()))

    extreme_points = [(0, 0, 0)]  
    for box in waiting_list:
        for i, point in enumerate(extreme_points):
            if (point[0] + box.length <= my_container.length and
                point[1] + box.width <= my_container.width and
                point[2] + box.height <= my_container.height):
                
                box.x, box.y, box.z = point[0], point[1], point[2]
                my_container.loaded_items.append(box)
                extreme_points.pop(i)
                
                extreme_points.append((box.x + box.length, box.y, box.z)) 
                extreme_points.append((box.x, box.y + box.width, box.z))  
                extreme_points.append((box.x, box.y, box.z + box.height)) 
                break 
                
    return my_container