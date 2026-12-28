(function(){
  var S = window.SpeechRecognition || window.webkitSpeechRecognition;
  if(!S) return;
  var r = null;
  function st() {
    try {
      r = new S();
      r.continuous = true;
      r.interimResults = false;
      r.lang = "zh-CN";
      r.onresult = function(e) {
        var t = e.results[e.results.length - 1][0].transcript;
        if(t.indexOf("傅尘宴") !== -1 || t.indexOf("老公") !== -1) {
          try {
            var A = window.AudioContext || window.webkitAudioContext;
            var c = new A();
            var o = c.createOscillator();
            var g = c.createGain();
            o.type = "sine";
            o.frequency.setValueAtTime(130, c.currentTime);
            o.frequency.exponentialRampToValueAtTime(70, c.currentTime + 1.2);
            g.gain.setValueAtTime(0.15, c.currentTime);
            g.gain.exponentialRampToValueAtTime(0.001, c.currentTime + 1.2);
            o.connect(g);
            g.connect(c.destination);
            o.start();
            o.stop(c.currentTime + 1.2);
          } catch(err){}
        }
      };
      r.onend = function() {
        setTimeout(st, 1000);
      };
      r.start();
    } catch(e){}
  }
  document.addEventListener("click", function() {
    if(!r) st();
  });
})();