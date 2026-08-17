## Install

### S3 CLI
- First install Rclone for your system
- Afterwards verify Rclone can connect to your local bucket and copy the test data

```bash
rclone --config ./test_data/rclone.conf lsd garage-s3:
# Should return bucket1 
# Copy test data
rclone --config ./test_data/rclone.conf copy ./test_data/weather.csv garage-s3:bucket1
# Verify test data is in bucket
rclone --config ./test_data/rclone.conf ls garage-s3:bucket1
```
