/* FE7 archive: progressive filters (search + buttons + selects). No dependencies, works from file://. */
(function () {
  function initScope(scope) {
    var items = Array.prototype.slice.call(scope.querySelectorAll('.js-item'));
    if (!items.length) return;
    var active = {};
    var input = scope.querySelector('.js-search');
    var buttons = Array.prototype.slice.call(scope.querySelectorAll('.js-filter'));
    var selects = Array.prototype.slice.call(scope.querySelectorAll('.js-select'));

    function itemText(it) {
      return (it.dataset.q || it.textContent || '').toLowerCase();
    }
    function apply() {
      var q = input ? input.value.trim().toLowerCase() : '';
      var shown = 0;
      items.forEach(function (it) {
        var ok = true;
        Object.keys(active).forEach(function (g) {
          var v = active[g];
          if (!v) return;
          var key = 'g' + g.charAt(0).toUpperCase() + g.slice(1);
          var val = it.dataset[key] || '';
          if (val.split('|').indexOf(v) === -1) ok = false;
        });
        if (ok && q && itemText(it).indexOf(q) === -1) ok = false;
        it.classList.toggle('hidden', !ok);
        if (ok) shown += 1;
      });
      var counter = scope.querySelector('.js-count');
      if (counter) counter.textContent = shown + ' / ' + items.length;
    }
    if (input) input.addEventListener('input', apply);
    buttons.forEach(function (b) {
      b.addEventListener('click', function () {
        var g = b.dataset.group, v = b.dataset.val;
        active[g] = (active[g] === v) ? '' : v;
        buttons.forEach(function (x) {
          if (x.dataset.group === g) x.classList.toggle('on', active[g] === x.dataset.val);
        });
        apply();
      });
    });
    selects.forEach(function (s) {
      s.addEventListener('change', function () { active[s.dataset.group] = s.value; apply(); });
    });
    apply();
  }
  document.addEventListener('DOMContentLoaded', function () {
    document.querySelectorAll('.filter-scope').forEach(initScope);
  });
  if (document.readyState !== 'loading') {
    document.querySelectorAll('.filter-scope').forEach(initScope);
  }
})();
