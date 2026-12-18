# MasterPlay — site de apresentação

Site estático (HTML/CSS, sem build) com a apresentação do app, a Política de Privacidade e os Termos de Uso
exigidos no cadastro da Play Store, e o conteúdo de demonstração para o revisor.

- `index.html`, `privacidade.html`, `termos.html` e `assets/`: o site.
- `demo/`: lista M3U, guia XMLTV, vídeos e capas de demonstração (tudo criado aqui, sem direitos de terceiros).
- `store/ficha-play-store.md`: todos os textos e respostas do Play Console.
- `assets/store/`: ícone, gráfico de recursos, banner da TV e capturas para a Play Store.

## Regerar o conteúdo

```
python3 scripts/gen_posters.py                          # capas e artes (SVG)
node scripts/render.js demo                             # capas/logos em PNG (Chrome headless)
python3 scripts/gen_demo.py --base https://SEU-SITE/demo   # vídeos, lista e guia
node scripts/render.js store                            # imagens da loja a partir de assets/screens/
```

`--base` precisa ser o endereço público onde a pasta `demo/` fica no ar.
