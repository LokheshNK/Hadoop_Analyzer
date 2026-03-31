from mrjob.job import MRJob

class GradeDistribution(MRJob):
    def mapper(self, _, line):
        if line.startswith("RollNo"):
            return
        cols = line.strip().split(",")
        grade = cols[11]   # Grade column index 11
        yield grade, 1

    def reducer(self, grade, counts):
        yield grade, sum(counts)

if __name__ == "__main__":
    GradeDistribution.run()
