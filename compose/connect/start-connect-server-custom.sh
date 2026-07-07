#!/bin/bash
/opt/spark/sbin/start-master.sh
SPARK_NO_DAEMONIZE=true /opt/spark/sbin/start-connect-server.sh \
  --conf spark.hadoop.fs.s3a.endpoint=http://garage:3900/ \
  --conf spark.hadoop.fs.s3a.access.key=localgarageadmin \
  --conf spark.hadoop.fs.s3a.secret.key=localgarageadmin \
  --conf spark.hadoop.fs.s3a.path.style.access=true \
  --conf spark.hadoop.fs.s3a.endpoint.region=garage \
  --conf spark.hadoop.fs.s3a.impl=org.apache.hadoop.fs.s3a.S3AFileSystem\
  spark://localhost:7077
