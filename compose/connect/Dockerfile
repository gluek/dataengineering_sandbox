FROM apache/spark:3.5.1

# include necessary jars for connect and s3 storage
COPY ./jars/ /opt/spark/jars
COPY start-connect-server-custom.sh /opt/spark/sbin/
