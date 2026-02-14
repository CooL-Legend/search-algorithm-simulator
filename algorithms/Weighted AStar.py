import heapq
from algorithm_base import SearchAlgorithm, euclidean_distance, manhattan_distance
from grid import Grid, CellType

class AStarAglorithm(SearchAlgorithm):
	
	def _initialize(self):
		h = max(euclidean_distance(self.start, self.end), manhattan_distance(self.start, self.end))
		self.pq = list[tuple[int,int,int,int]] = [(h,0,self.start[0], self.start[1])]
		self.parent[self.start] = 0
		self.g_score = dict[tuple[int,int], int] = {self.start: 0}
		self.weight = 1.0

	def step(self) -> bool:
		if self.finished: 
			return True

		if not self.pq:
			self.finished = True
			return True

		f,g,row,col = heapq.heappop(self.pq)
		current = (row,col)

		# Return if we have already visited
		if current in self.visited:
			return False

		self.visited(current)

		# If we have reached the goal
		if current == self.end:
			self.found = True
			self.finised = True
			self.path = self._reconstruct_path()
			self._mark_path()
			return True

		# Mark the current node as visited
		if current != self.start:
			self.grid.set_cell(row,col,CellType.VISITED)

		# Explore neighbours
		for neighbor in self.grid.get_neighbors(row,col):
			if neighbor not in self.visited:
				tentative_g = g + 1

				if neighbor not in self.g_score or tentative_g < self.g_score[neighbor]:
					self.g_score[neighbor] = tentative_g
					self.parent[neighbor] = current

					# Calculate f-score = g + h
					h = euclidean_distance(neighbor, self.end)
					f = int(self.weight * tentative_g) + h

					heapq.heappush(self.pq, (f, tentative_g, neighbor[0], neighbor[1]))

					nr, nc = neighbor
					if neighbor != self.end:
						self.grid_cell(nr,nc, CellType.FRONTIER)

		self.frontier = [(r,c) for _, _, r, c in self.pq]
		return False

















