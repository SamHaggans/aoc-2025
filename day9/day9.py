class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    @classmethod
    def parse_from_str(c, st):
        (x, y) = (int(a) for a in st.strip().split(","))
        return Point(x, y)
    
    def distance(self, other):
        return (abs(self.x - other.x), abs(self.y - other.y))
    

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y
    
    def __hash__(self):
        return hash(hash(self.x) + hash(self.y))
    
    def __str__(self):
        return f"{self.x},{self.y}"
    
    def __repr__(self):
        return f"{self.x},{self.y}"
    
    
class PointLine:
    def __init__(self, p1, p2):
        # Directional p1 to p2 in terms of direction
        self.p1 = p1
        self.p2 = p2
        self.vertical = (p1.x == p2.x)
        if self.vertical:
            self.greater = p1.y > p2.y
        else:
            self.greater = p1.x < p2.x
    
    def point_is_on_side_of_line(self, p):
        if self.vertical:
            if self.greater:
                return p.x >= self.p1.x
            else:
                return p.x <= self.p1.x
        else:
            if self.greater:
                return p.y >= self.p1.y
            else:
                return p.y <= self.p1.y

    def span(self):
        if self.vertical:
            return (self.p1.y, self.p2.y)
        else:
            return (self.p1.x, self.p2.x)
        
        
    def __repr__(self):
        return f"({self.p1}-{self.p2})"
    def __hash__(self):
        return hash(hash(self.p1) + hash(self.p2))

    def __eq__(self, other):
        return hash(self) == hash(other)
    
    def intersects(self, other):
        if other.p1 == self.p1:
            return self.p1
        if other.p2 == self.p2:
            return self.p2
        if other.p1 == self.p2:
            return self.p2
        if other.p2 == self.p1:
            return self.p1
        if self.vertical:
            if other.vertical:
                return False
            other_span = sorted(other.span())
            self_span = sorted(self.span())

            if other_span[0] <= self.p1.x and self.p1.x <= other_span[1] and self_span[0] < other.p1.y and other.p1.y < self_span[1]:
                return Point(self.p1.x, other.p1.y)
            return False
        else:
            if not other.vertical:
                return False
            other_span = sorted(other.span())
            self_span = sorted(self.span())
            ans = [other_span[0] <= self.p1.y , self.p1.y <= other_span[1], self_span[0] < other.p1.x, other.p1.x < self_span[1] ]
            if all(ans):
                return Point(other.p1.x, self.p1.y)
            return False

def validate_point_inside(other, lines, vertical):
    if vertical:
        lfilter = filter(lambda line: line.vertical and sorted(line.span())[0] <= other.y and sorted(line.span())[1] >= other.y, lines)
        sort = sorted(lfilter, key=lambda line: line.p1.x)
        found = False
        i = 0
        for i, line in enumerate(sort):
            if line.p1.x == other.x:
                return True
            if line.p1.x > other.x:
                found = True
                break
        
        if i > 0 and found:
            assert(sort[i].vertical)
            return sort[i-1].point_is_on_side_of_line(other) and sort[i].point_is_on_side_of_line(other)
        else:
            return False
    else:
        lfilter = filter(lambda line: not line.vertical and sorted(line.span())[0] <= other.x and sorted(line.span())[1] >= other.x, lines)
        sort = sorted(lfilter, key=lambda line: line.p1.y)
        found = False
        i = 0
        for i, line in enumerate(sort):
            if line.p1.y == other.y:
                return True
            if line.p1.y > other.y:
                found = True
                break
        if i > 0 and found:
            return sort[i-1].point_is_on_side_of_line(other) and sort[i].point_is_on_side_of_line(other)
        else:
            return False

def main(filename):
    points: list[Point] = []
    with open(filename, "r") as f:
        for row, line in enumerate(f.readlines()):
            points.append(Point.parse_from_str(line))

    lines = []
    for p1, p2 in zip(points, (points[1:] + [points[0]])):
        lines.append(PointLine(p1, p2))
    
    l1 = PointLine(Point(5,0), Point(10, 0))
    l2 = PointLine(Point(7,-1), Point(7, 10))
    #l2 = PointLine(Point(10,11), Point(5, 11))
    ltest = [l1, l2]
    p = Point(9, 1)
    print(l1.intersects(l2))
    #exit(0)

    print(lines)
    print(PointLine(Point(5, 7), Point(5,9)) in lines)
    print([hash(line) for line in lines])
    print(hash(PointLine(Point(5, 7), Point(5,9))))
    #exit(10)
    max_area = 0
    areaval = 0
    best_rect = []
    for i, p1 in enumerate(points):
        print(f"Done with {i}/{len(points)}")
        for p2 in points:
            if p1 == p2:
                continue
            #if areaval == 1539238860:
                #exit(0)
                
            areaval = (1 + abs(p1.x - p2.x)) * (1 + abs(p1.y - p2.y))

            #print(f"TOP LEVEL {p1} {p2} {areaval}")
            x_span = sorted([p1.x, p2.x])
            y_span = sorted([p1.y, p2.y])            
            
            #if areaval <= max_area:
                #print(f"Skipping check for {p1} {p2} {areaval}")
                #continue
            do_break = False
            for innerpoint in points:
                if x_span[0] < innerpoint.x and innerpoint.x < x_span[1] and y_span[0] < innerpoint.y and  innerpoint.y < y_span[1]:
                    do_break = True
                    break
            if do_break:
                #print("Span 1 bad")
                continue
            x_span = [x_span[0] + 1, x_span[1] - 1]
            y_span = [y_span[0] + 1, y_span[1] - 1]
            #if areaval <= max_area:
                #print(f"Skipping check for {p1} {p2} {areaval}")
                #continue
            do_break = False
            for innerpoint in points:
                if x_span[0] <= innerpoint.x and innerpoint.x <= x_span[1] and y_span[0] <= innerpoint.y and  innerpoint.y <= y_span[1]:
                    do_break = True
                    break
            if do_break:
                #print("Span 2 bad")
                continue
            other = Point(p1.x, p2.y)
            other2 = Point(p2.x, p1.y)
            # all_lines = [PointLine(p1, other), PointLine(other, p2), PointLine(p2, other2), PointLine(other2, p1)]
            # any_intersection = False
            # bad_intersections = []
            # for line in all_lines:
            #     #print(f"Inner checking of {line}")
            #     intersections = []
            #     for main_line in lines:
            #         ans = line.intersects(main_line)
            #         if ans:
            #             intersections.append(ans)
            #     intersections = list(set(intersections))
            #     if len(intersections) > 1:
            #         for p11, p12 in zip(intersections[::], (intersections[1::] + [intersections[0]])):
            #             #print(f"Checking line {p11} {p12}")
            #             if PointLine(p11, p12) in lines or PointLine(p12, p11) in lines:
            #                 #print(f"Ok because {p11} {p12}")
            #                 continue
            #             else:
            #                 any_intersection = True
            #                 bad_intersections = intersections
            #                 break
            # if any_intersection:
            #     #print(f"Failed {bad_intersections}")
            #     continue
            checks = [ validate_point_inside(other, lines, True), validate_point_inside(other, lines, False), validate_point_inside(other2, lines, True), validate_point_inside(other2, lines, False)]
            if not all(checks):
                #print(f"original rectangle checks not good {checks}")
                continue

            new_points = [Point(x_span[0], y_span[0]), Point(x_span[0], y_span[1]), Point(x_span[1], y_span[0]), Point(x_span[1], y_span[1])]
            do_break = False
            for point in new_points:
                if not validate_point_inside(point, lines, True):
                    do_break = True
                    break
                if not validate_point_inside(point, lines, False):
                    do_break = True
                    break
            if do_break:
                #print("secondary rectangle checks not good")
                continue
            max_area = max(max_area, areaval)
            #if areaval == 1539238860:
                #exit(0)
            best_rect = [p1, p2]
                    #print(f"Updating to {max_area} with {p1} {p2}")

            
    print(max_area)
    print(best_rect)
    

            


            

if __name__ == "__main__":
    main("input.txt")