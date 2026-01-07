package spark.streaming;

import org.apache.spark.sql.Dataset;
import org.apache.spark.sql.Row;
import org.apache.spark.sql.SparkSession;
import org.apache.spark.sql.streaming.StreamingQuery;

public class StreamWordCount {

    public static void main(String[] args) throws Exception {

        SparkSession spark = SparkSession.builder()
                .appName("WordCountStreaming")
                .master("local[*]")
                .getOrCreate();

        // تقليل مستوى السجلات لعرض الجدول فقط
        spark.sparkContext().setLogLevel("ERROR");

        Dataset<Row> lines = spark.readStream()
                .format("socket")
                .option("host", "0.0.0.0")   // مهم جدًا في WSL
                .option("port", 9999)
                .load();

        Dataset<Row> words = lines
                .selectExpr("explode(split(value, ' ')) as word");

        Dataset<Row> counts = words.groupBy("word").count();

        StreamingQuery query = counts.writeStream()
                .outputMode("complete")
                .format("console")
                .option("truncate", "false")
                .start();

        query.awaitTermination();
    }
}

