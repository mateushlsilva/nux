APP_NAME = nux

init-setup:
	pip3 install --no-cache-dir -r requirements.txt
	make model-download
	echo "✅ Setup criado."

remove-setup:
	pip3 uninstall -r requirements.txt -y
	rm -rf ./nux/models
	echo "🗑️ Setup removido."

model-download:
	python3 nux/main.py --model Phi-3-mini-128k-instruct.Q4_K_S.gguf \
    	-d QuantFactory/Phi-3-mini-128k-instruct-GGUF

