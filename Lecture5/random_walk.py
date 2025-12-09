import matplotlib.pyplot as plt
import numpy as np
import random

class RandomWalker():
    def __init__(self, step_count, options=[-1,1]):
         self.step_count = step_count
        #  random.seed(0)
         self.options = options

    def sample_path(self):
        path = [0]
        ops = self.options
        for i in range(self.step_count):
            x = random.choice(ops)
            path.append(path[-1]+ x)
        return path
    def sample_choice(self):
        result = []
        ops = self.options
        for i in range(self.step_count):
            x = random.choice(ops)
            result.append(x)
        return result

class GraphShow():
    def __init__(self, data, figsize=(6,6), ):
        self.figsize = figsize
        self.data = data

    def draw_cartesian_plane(self, ax=None):
        """
            Draw cartesian graph
        """
        if ax is None:
            ax = plt.gca()           
        # 1. Remove 
        ax.spines['right'].set_color('none')
        ax.spines['top'].set_color('none')
        # 2. Move axes to middle
        ax.spines['bottom'].set_position(('data', 0))
        ax.spines['left'].set_position(('data', 0))
        # 3. Set the location of points
        ax.xaxis.set_ticks_position('bottom')
        ax.yaxis.set_ticks_position('left')
        # 4. Add grid
        ax.grid(True, linestyle='--', alpha=0.6)

    def draw_walk(self):
        plt.figure(figsize=self.figsize)
        self.draw_cartesian_plane()
        y_values = self.data
        x_values = np.arange(len(y_values))
        plt.plot(x_values, y_values, label='Random Walk', color='blue', linewidth=1)

        last_x = x_values[-1]
        last_y = y_values[-1]
        plt.plot(last_x, last_y, 'ro', markersize=8)
        plt.text(last_x + 0.5, last_y, f'End({last_x}, {last_y})')


    def visualize(self):
        max_step = len(self.data)
        max_val = max(map(abs, self.data)) + 2
        plt.xlim(0, max_step + 1)
        plt.ylim(-max_val, max_val)
        plt.title("Random Walk Simulation")
        plt.legend()
        plt.show()


    def histogram(self, bins=30):
        plt.figure(figsize=self.figsize)
        plt.hist(self.data, bins=bins, color='skyblue', edgecolor='black')
        plt.title("Distibutions of Results")
        plt.xlabel("End Point")
        plt.ylabel("Frequency")
        plt.show()


class WalkStatistics():
    def __init__(self, data):
        self.data = data

    def average_forward(self):
        return self.data.count(1)/len(self.data)
    def average_back(self):
        return self.data.count(-1)/len(self.data)
    
    def simulation_mean(self):
        return np.mean(self.data)
    
    def simulation_variance(self):
        return np.var(self.data)

### Random Walk Simulation
# walker = RandomWalker(10000)
# walk_data = walker.sample_path()
# choice_data = walker.sample_choice()
# graph = GraphShow(data=walk_data)
# stats = WalkStatistics(choice_data)
# print(stats.average_forward(), stats.average_back())
# graph.draw_walk()
# graph.visualize()

### Random Walk Multi
# simulations = 1000
# end_points =[]
# walker = RandomWalker(step_count=100)
# stats_sim = WalkStatistics(end_points)

# for i in range(simulations):
#     path = walker.sample_path()
#     end_points.append(path[-1])

# print(f"Average of endpoints :{stats_sim.simulation_mean()}")
# print(f"Variance of endpoints :{stats_sim.simulation_variance()}")
# graph_h = GraphShow(data=end_points)
# graph_h.histogram()