TEX = pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build

main.pdf: main.tex references.bib Makefile
	mkdir -p build
	$(TEX) main.tex
	cd build && BIBINPUTS=..: bibtex main
	$(TEX) main.tex
	$(TEX) main.tex
	cp build/main.pdf $@
