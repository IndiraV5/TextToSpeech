import boto3
import urllib.parse

s3 = boto3.client('s3')
polly = boto3.client('polly')

def lambda_handler(event, context):

    print(event)

    bucket = event['Records'][0]['s3']['bucket']['name']
    key = urllib.parse.unquote_plus(
        event['Records'][0]['s3']['object']['key']
    )

    print("KEY:", key)

    response = s3.get_object(Bucket=bucket, Key=key)
    text = response['Body'].read().decode('utf-8')

    # Polly (safe limit handling)
    text = text[:3000]

    audio = polly.synthesize_speech(
        Text=text,
        OutputFormat='mp3',
        VoiceId='Joanna'
    )['AudioStream'].read()

    output_key = key.replace('input/', 'output/').replace('.txt', '.mp3')

    s3.put_object(
        Bucket=bucket,
        Key=output_key,
        Body=audio,
        ContentType='audio/mpeg'
    )

    return {
        'statusCode': 200,
        'body': 'Success'
    }