# Cenas 3D do site

Geram as imagens de `images/real/`. Requer Python 3.13 e
`pip install bpy numpy scipy pillow`. Rode dentro desta pasta:

```bash
python3 navio.py 3000 40 "$PWD/n2.png" && python3 espuma.py n2.png navio
python3 veiculos.py aviao 1200 48 "$PWD/v-aviao.png"
python3 veiculos.py caminhao 1500 40 "$PWD/v-caminhao.png"
python3 veiculos.py trem 2300 28 "$PWD/v-trem.png"
python3 veiculos.py trilho 2640 24 "$PWD/v-trilho.png"
python3 agua.py d && python3 agua.py m && python3 agua.py f
python3 fundos.py rio && python3 fundos.py ceu && python3 fundos.py asfalto
python3 final.py
```

Os números são largura em pixels e qualidade. O `final.py` pinta a logo no
contêiner, reduz e grava tudo em `images/real/`.
