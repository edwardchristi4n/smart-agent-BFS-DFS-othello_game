from .agent import PathFindingAgent
from .maps import peta_1, peta_2, peta_3

class DFSAgent(PathFindingAgent):
    
    def find_path(self, max_steps=10000):
        stack = []
        stack.append(('', (self.x, self.y)))
        
        visited = set()
        steps_count = 0

        while stack and steps_count < max_steps:
            steps_count += 1
            path, (row, col) = stack.pop()

            if (row, col) in visited:
                continue
            visited.add((row, col))

            if (row, col) == (self.goal_x, self.goal_y):
                self.path_direction = path
                self.path_coordinate = self.reconstruct_coordinates(path)
                return path

            for n_row, n_col in self.get_neighbors((row, col), "DFS"):
                move = ''
                if n_row < row: move = 'U'
                elif n_row > row: move = 'D'
                elif n_col < col: move = 'L'
                elif n_col > col: move = 'R'

                if (n_row, n_col) not in visited:
                    stack.append((path + move, (n_row, n_col)))
                    

        return None


if __name__ == "__main__":
    agent = DFSAgent(peta_3)
    agent.find_path()
    
    print("Path:", agent.path_direction)
    print("Steps:", agent.steps)
    print("Coordinates:", agent.path_coordinate)
    print("Start:", agent.x, agent.y)
    print("Goal:", agent.goal_x, agent.goal_y)
    
    # animasi
    agent.display(agent.path_direction)
