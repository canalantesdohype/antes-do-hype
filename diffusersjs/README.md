# IA que gera imagem dentro do Chrome (Diffusers.js)

Demo do vídeo "IA que pinta dentro do Chrome, de graça: testei o Diffusers.js".

**Para testar:** rode `python3 -m http.server` nesta pasta e abra http://localhost:8000 num Chrome com WebGPU. Na primeira vez o navegador baixa cerca de 3,9 GB.

Para mudar o texto da imagem: `http://localhost:8000/?prompt=a red boat, oil painting`

| Arquivo | O que é |
|---|---|
| `index.html` | a página inteira do teste |
| `rodar.mjs` | abre a página no Chrome sem janela e salva a imagem e os tempos |
| `saidas/` | as duas imagens do vídeo e os tempos medidos |

Medido num Mac M2 com 8 GB, imagem de 512x512: na primeira vez, 194,7 s para baixar e carregar o modelo e 110,1 s para gerar; na segunda, 4,5 s e 94,9 s.

Modelo: [Bonsai Image 4B](https://huggingface.co/prism-ml/bonsai-image-ternary-4B-mlx-2bit), da PrismML. A licença do modelo é a da página dele.
O Diffusers.js ainda é versão de teste (`0.0.1-preview.2`), então o código pode mudar.
