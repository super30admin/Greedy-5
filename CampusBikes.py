from typing import List

class Solution:
    def assignBikes(
        self,
        workers: List[List[int]],
        bikes: List[List[int]]
    ) -> List[int]:

        n = len(workers)
        m = len(bikes)

        pairs = []

        # Generate every possible worker-bike pair
        for i in range(n):
            for j in range(m):

                # Calculate Manhattan distance
                distance = (
                    abs(workers[i][0] - bikes[j][0])
                    + abs(workers[i][1] - bikes[j][1])
                )

                # Store distance, worker index and bike index
                pairs.append((distance, i, j))

        # Sort by:
        # 1. Smallest distance
        # 2. Smallest worker index
        # 3. Smallest bike index
        pairs.sort()

        # -1 indicates that a worker has no assigned bike
        result = [-1] * n

        # Track bikes that have already been assigned
        used_bikes = set()

        assigned = 0

        for distance, worker, bike in pairs:

            # Both worker and bike must be available
            if (
                result[worker] == -1
                and bike not in used_bikes
            ):

                # Assign the bike to the worker
                result[worker] = bike

                # Mark the bike as unavailable
                used_bikes.add(bike)

                assigned += 1

                # Stop when all workers have bikes
                if assigned == n:
                    break

        return result


# Time Complexity: O(n * m * log(n * m))
# n is the number of workers.
# m is the number of bikes.
#
# Generating all worker-bike pairs takes O(n * m).
# Sorting n * m pairs takes O(n * m * log(n * m)).
# Processing the sorted pairs takes O(n * m).
#
# Overall: O(n * m * log(n * m)).

# Auxiliary Space Complexity: O(n * m)
# The pairs list stores n * m tuples.
# The used_bikes set stores at most n assigned bikes.
# Python sorting may also use O(n * m) temporary space.
#
# Overall: O(n * m).

# Output Space Complexity: O(n)
# The result array contains one bike index per worker.