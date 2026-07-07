#!/bin/bash
mkdir -p jars
wget -O ./jars/spark-connect_2.12-3.5.1.jar https://repo1.maven.org/maven2/org/apache/spark/spark-connect_2.12/3.5.1/spark-connect_2.12-3.5.1.jar
wget -O ./jars/spark-launcher_2.12-3.5.1.jar https://repo1.maven.org/maven2/org/apache/spark/spark-launcher_2.12/3.5.1/spark-launcher_2.12-3.5.1.jar
wget -O ./jars/hadoop-aws-3.3.4.jar https://repo1.maven.org/maven2/org/apache/hadoop/hadoop-aws/3.3.4/hadoop-aws-3.3.4.jar
wget -O ./jars/aws-java-sdk-bundle-1.12.26.jar https://repo1.maven.org/maven2/com/amazonaws/aws-java-sdk-bundle/1.12.260/aws-java-sdk-bundle-1.12.260.jar
