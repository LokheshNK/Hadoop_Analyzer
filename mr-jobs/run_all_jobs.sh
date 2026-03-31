#!/bin/bash
set -e

NAMENODE=namenode:8020
HDFS_INPUT=hdfs://$NAMENODE/user/hadoop/marks/input
HDFS_OUTPUT=hdfs://$NAMENODE/user/hadoop/marks/output

echo "Waiting for NameNode to leave safe mode..."
until hdfs dfsadmin -safemode get 2>/dev/null | grep -q "Safe mode is OFF"; do
    echo "  Still in safe mode, waiting..."
    sleep 5
done
echo "NameNode is ready."

echo "Setting up HDFS directories..."
hdfs dfs -mkdir -p $HDFS_INPUT
hdfs dfs -put -f /data/students.csv $HDFS_INPUT/

echo "Copying input locally for mrjob local mode..."
mkdir -p /tmp/mrjob_input
hdfs dfs -get $HDFS_INPUT/students.csv /tmp/mrjob_input/students.csv

echo "Running MapReduce jobs (local mode)..."
mkdir -p /data/results

for JOB in grade_distribution subject_average dept_analysis top_rankers pass_fail histogram; do
    echo "  -> $JOB"
    python $JOB.py -r local /tmp/mrjob_input/students.csv > /data/results/$JOB.txt
done

echo "Uploading results to HDFS..."
for JOB in grade_distribution subject_average dept_analysis top_rankers pass_fail histogram; do
    hdfs dfs -mkdir -p $HDFS_OUTPUT/$JOB
    hdfs dfs -put -f /data/results/$JOB.txt $HDFS_OUTPUT/$JOB/part-00000
done

echo "Results ready."
