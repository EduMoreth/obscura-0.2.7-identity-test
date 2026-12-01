cd /tmp
echo "START"
curl -sL https://github.com/h4ckf0r0day/obscura/releases/latest/download/obscura-x86_64-linux.tar.gz -o o.tgz; echo "curl rc $? size $(stat -c %s o.tgz 2>&1)"
tar xzf o.tgz; echo "tar rc $?"
C=$(find /ms-playwright -type f -name chrome | head -1)
echo "V obscura $(./obscura --version 2>&1) sha $(sha256sum obscura | cut -c1-64)"
echo "V chrome $($C --version 2>&1) path $C"
echo "V host $(nproc) vcpu $(free -m | sed -n 2p)"
t(){ s=$(date +%s%N); timeout 60 "$@" >/dev/null 2>&1; rc=$?; e=$(date +%s%N); echo "$(( (e-s)/1000000 ))ms rc$rc"; }
for u in https://example.com/ https://news.ycombinator.com/ https://moreth.ai/ https://brainlegal.ai/ https://pt.wikipedia.org/wiki/Lei_Geral_de_Prote%C3%A7%C3%A3o_de_Dados_Pessoais; do
echo "S obscura $u bytes $(timeout 60 ./obscura fetch $u --dump html 2>/dev/null | wc -c)"
echo "S chrome $u bytes $(timeout 60 $C --headless=new --no-sandbox --disable-gpu --dump-dom $u 2>/dev/null | wc -c)"
for i in 1 2 3 4 5; do
echo "R obscura $u $(t ./obscura fetch $u --dump html)"
echo "R obscura-stealth $u $(t ./obscura --stealth fetch $u --dump html)"
echo "R chrome $u $(t $C --headless=new --no-sandbox --disable-gpu --dump-dom $u)"
done; done
P=https://tls.peet.ws/api/clean
echo "TLS obscura $(timeout 60 ./obscura fetch $P --dump text 2>/dev/null | tr -d '\n' | head -c 1000)"
echo "TLS obscura-stealth $(timeout 60 ./obscura --stealth fetch $P --dump text 2>/dev/null | tr -d '\n' | head -c 1000)"
echo "TLS chrome $(timeout 60 $C --headless=new --no-sandbox --disable-gpu --dump-dom $P 2>/dev/null | tr -d '\n' | head -c 1200)"
echo DONE
sleep infinity
