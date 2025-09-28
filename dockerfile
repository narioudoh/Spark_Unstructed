FROM bitnami/spark:latest

# Install wget and unzip if not present
USER root
RUN apt-get update && apt-get install -y wget unzip

# Download Hadoop 2.7.7 and extract to /opt/hadoop
RUN wget https://archive.apache.org/dist/hadoop/core/hadoop-2.7.7/hadoop-2.7.7.tar.gz \
    && tar -xzf hadoop-2.7.7.tar.gz -C /opt/ \
    && mv /opt/hadoop-2.7.7 /opt/hadoop \
    && rm hadoop-2.7.7.tar.gz

# Create Hadoop bin directory if not exists
RUN mkdir -p /opt/hadoop/bin

# Download winutils.exe and place in Hadoop bin
RUN wget -O /opt/hadoop/bin/winutils.exe https://github.com/steveloughran/winutils/raw/master/hadoop-2.7.1/bin/winutils.exe

# Set environment variables
ENV HADOOP_HOME=/opt/hadoop
ENV PATH=$PATH:/opt/hadoop/bin

# Download AWS dependencies
ADD  https://repo1.maven.org/maven2/org/apache/hadoop/hadoop-aws/3.3.1/hadoop-aws-3.3.1.jar\  /opt/bitnami/spark/jars/
ADD    https://repo1.maven.org/maven2/com/amazonaws/aws-java-sdk/1.11.469/aws-java-sdk-1.11.469.jar\ /opt/bitnami/spark/jars/ 
ADD    https://repo1.maven.org/maven2/com/amazonaws/aws-java-sdk-core/1.11.469/aws-java-sdk-core-1.11.469.jar\ /opt/bitnami/spark/jars/ 
ADD   https://repo1.maven.org/maven2/com/amazonaws/aws-java-sdk-s3/1.11.469/aws-java-sdk-s3-1.11.469.jar\  /opt/bitnami/spark/jars/

# Set working directory (optional)
WORKDIR /opt/bitnami/spark

# Default command (optional, can be overridden by docker-compose)
CMD ["bash"]