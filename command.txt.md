Linux:

curl \-X POST localhost:8080/transform \-H 'Content-Type: application/json' \-d '\[\[32,64,128\],\[170,160,150\],\[20,10,20\]\]'

curl -X POST localhost:8081/transform/image -H 'Content-Type: image/jpg' --data-binary @cabin.jpg -o out.jpg

Windows:

curl.exe -X POST http://localhost:8081/transform -H "Content-Type: application/json" -d "[[32,64,128],[170,160,150],[20,10,20]]"

curl.exe -X POST localhost:8080/transform/image -H "Content-Type: image/jpg" --data-binary "@cabin.jpg" -o blur.jpg
curl.exe -X POST localhost:8081/transform/image -H "Content-Type: image/jpg" --data-binary "@cabin.jpg" -o emboss.jpg
curl.exe -X POST localhost:8082/transform/image -H "Content-Type: image/jpg" --data-binary "@cabin.jpg" -o outline.jpg
curl.exe -X POST localhost:8083/transform/image -H "Content-Type: image/jpg" --data-binary "@cabin.jpg" -o sharpen.jpg