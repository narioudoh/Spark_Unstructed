
from pyspark.sql import SparkSession
from pyspark.sql.types import *
from config.config import configuration
from config.config import paths
from utills import *


def define_udfs():
        udfs= define_udfs()
        return{
                'filename': udfs(get_filename,StringType()),
                'id': udfs(get_id , StringType()),
                'species': udfs(get_species,StringType()),
                'scientificName': udfs(get_scientificName,StringType()),
                'habitat': udfs(get_habitat,StringType()),
                'diet': udfs(get_diet, StructType([
                        StructField('type', StringType(), nullable=True),
                        StructField('foods', StringType(),nullable= True)
                ])),
                'status': udfs(get_status, StringType(), nullable = True),
                'lifespan': udfs(get_lifespan, StructType(
                        StructField('wild', IntegerType(), nullable=True),
                        StructField('capativity', IntegerType(),nullable= True)
                )),
                'weight': udfs(get_diet, StructType(
                        StructField('min', IntegerType(), nullable=True),
                        StructField('max', IntegerType(),nullable= True),
                        StructField('unit', StringType(), nullable= True)
                ))
        } 
        

if __name__ == "__main__":
    spark =(SparkSession.builder.appName("Aws-unstructed-streams")
            .config("spark.hadoop.fs.s3a.access.key", configuration.get('AWS_ACCESS_KEY')) 
            .config("spark.hadoop.fs.s3a.secret.key", configuration.get('AWS_SECRET_KEY')) 
            .config("spark.hadoop.fs.s3a.impl", "org.apache.hadoop.fs.s3a.S3AFileSystem") 
            .config("spark.hadoop.fs.s3a.aws.credentials.provider", "org.apache.hadoop.fs.s3a.SimpleAWSCredentialsProvider") 
            .getOrCreate()
            )
    # remmember to add file paths for the sourcess
    
    textpath = paths.get('text')
    audiopath= paths.get('audio'),
    pdfpath= paths.get('pdf'),
    jsonpath= paths.get('json'),
    csvpath= paths.get('csv'),
    imagepath=paths.get('image'),
    videopath= paths.get('video')
    
    
dataSchema_json = StructType({
        StructField('filename', StringType(),nullable= True),
        StructField('id', StringType(),nullable= True),
        StructField('species', StringType(),nullable= True),
        StructField('scientificName', StringType(),nullable= True),
        StructField('habitat', StringType(),nullable= True),
        StructField('diet', StringType(),nullable= True),
        StructField('lifespan', IntegerType(),nullable= True),
        StructField('weight', IntegerType(), nullable= True),
        StructField('status', StringType(), nullable= True)
        })
   


jobs_df =spark.readStream\
        .format('Json')\
        .options('wholetexts', True)\
        .load(jsonpath)

jobs_df.show()

query = (jobs_df
        .writeStream
        .outputMode("append") 
    .format("console") 
    .start())

query.awaitTermination()