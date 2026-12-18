.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1526 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1526 demo
grafico:
	./bin/ara1526 grafico assets/grafico.svg
serve:
	./bin/ara1526 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1526 grafico /tmp/ara1526-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1526-grafico-check.svg
	./bin/ara1526 demo > /dev/null
	./bin/ara1526 calendar exemplo/guarda.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
