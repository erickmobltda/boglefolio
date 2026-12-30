-- Filtro do pandoc: simplifica tabelas da wiki para caberem em tabela Markdown.
-- Expande rowspan/colspan, junta cabecalhos de varias linhas e desfaz tabelas usadas so como layout.
-- Celulas de cabecalho chegam marcadas com U+E000 pelo converter_xml.py.
local MARCA = utf8.char(0xE000)

-- alvo de link interno sem espacos nem parenteses, para o converter_xml.py resolver depois
function Link(l)
  l.title = ''
  if not l.target:match('^%a+://') and not l.target:match('^[#/]') and not l.target:match('^mailto:') then
    l.target = l.target:gsub('[()<> ]', function(c) return string.format('%%%02X', c:byte()) end)
  end
  return l
end

local function junta(blocos)
  local out = pandoc.Inlines{}
  local function add(ils)
    if #ils == 0 then return end
    if #out > 0 then out:insert(pandoc.Str(';')); out:insert(pandoc.Space()) end
    out:extend(ils)
  end
  for _, b in ipairs(blocos) do
    if b.t == 'Plain' or b.t == 'Para' or b.t == 'Header' then add(b.content)
    elseif b.t == 'BulletList' or b.t == 'OrderedList' then for _, it in ipairs(b.content) do add(junta(it)) end
    elseif b.t == 'DefinitionList' then
      for _, it in ipairs(b.content) do add(it[1]); for _, def in ipairs(it[2]) do add(junta(def)) end end
    elseif b.t == 'BlockQuote' or b.t == 'Div' then add(junta(b.content))
    elseif b.t == 'CodeBlock' then add(pandoc.Inlines{pandoc.Code((b.text:gsub('%s+', ' ')))})
    else local s = pandoc.utils.stringify(b); if s ~= '' then add(pandoc.Inlines{pandoc.Str(s)}) end end
  end
  return out:walk{LineBreak = function() return pandoc.Space() end, SoftBreak = function() return pandoc.Space() end}
end

local function linhas(t)
  local ls = {}
  for _, r in ipairs(t.head.rows) do ls[#ls + 1] = r end
  for _, b in ipairs(t.bodies) do
    for _, r in ipairs(b.head) do ls[#ls + 1] = r end
    for _, r in ipairs(b.body) do ls[#ls + 1] = r end
  end
  for _, r in ipairs(t.foot.rows) do ls[#ls + 1] = r end
  return ls
end

function Table(t)
  local ls, blocos_cel, layout = linhas(t), {}, false
  for _, r in ipairs(ls) do
    for _, c in ipairs(r.cells) do
      if #c.contents > 0 then blocos_cel[#blocos_cel + 1] = c end
      for _, b in ipairs(c.contents) do if b.t == 'Table' or b.t == 'Header' then layout = true end end
    end
  end
  local legenda = pandoc.utils.blocks_to_inlines(t.caption.long)
  local antes = pandoc.Blocks{}
  if #legenda > 0 then antes:insert(pandoc.Para{pandoc.Strong(legenda)}) end
  if #blocos_cel == 0 then return antes end
  if #t.colspecs == 1 or #blocos_cel == 1 then layout = true end
  if layout then
    for _, c in ipairs(blocos_cel) do antes:extend(c.contents) end
    return antes
  end

  -- grade com spans expandidos; celula repetida por span guarda a origem
  local grade, ocupada, ncol = {}, {}, 0
  for i = 1, #ls do grade[i] = {}; ocupada[i] = ocupada[i] or {} end
  for i, r in ipairs(ls) do
    local j = 1
    for _, c in ipairs(r.cells) do
      while grade[i][j] do j = j + 1 end
      local il = junta(c.contents)
      local texto = pandoc.utils.stringify(il)
      local cel = {il = il, cab = texto:find(MARCA, 1, true) ~= nil, vazia = texto:gsub(MARCA, ''):match('^%s*$') ~= nil, span = c.col_span, preench = #c.contents == 0}
      for a = 0, c.row_span - 1 do
        for b = 0, c.col_span - 1 do if grade[i + a] and not grade[i + a][j + b] then grade[i + a][j + b] = cel end end
      end
      j = j + c.col_span
    end
    for k in pairs(grade[i]) do if k > ncol then ncol = k end end
  end

  local ini = 1
  -- linha unica que ocupa a largura toda = titulo
  while grade[ini] and grade[ini][1] and grade[ini][1].span >= ncol and ncol > 1 and ini < #ls do
    if not grade[ini][1].vazia then antes:insert(pandoc.Para{pandoc.Strong(grade[ini][1].il)}) end
    ini = ini + 1
  end
  -- linhas iniciais so com celulas de cabecalho
  local fim = ini - 1
  while grade[fim + 1] do
    if fim >= ini and grade[fim + 1][1] and grade[fim + 1][1].span >= ncol then break end
    local ok = false
    for j = 1, ncol do
      local c = grade[fim + 1][j]
      if c and c.cab then ok = true elseif c and not c.preench then ok = false; break end
    end
    if not ok then break end
    fim = fim + 1
  end
  if fim >= #ls then fim = ini - 1 end

  local cab = {}
  for j = 1, ncol do
    local il, ultimo = pandoc.Inlines{}, nil
    for i = ini, fim do
      local c = grade[i][j]
      if c and c ~= ultimo and not c.vazia then
        if #il > 0 then il:extend{pandoc.Space(), pandoc.Str('/'), pandoc.Space()} end
        il:extend(c.il)
      end
      ultimo = c
    end
    cab[j] = il
  end
  local corpo = {}
  for i = fim + 1, #ls do
    local l, cheia = {}, false
    for j = 1, ncol do
      local c = grade[i][j]
      local repete = j > 1 and c and c.span >= ncol
      l[j] = pandoc.Blocks{pandoc.Plain(c and not repete and c.il or {})}
      if c and not c.vazia then cheia = true end
    end
    if cheia then corpo[#corpo + 1] = l end
  end
  -- colunas totalmente vazias (bandeiras, espacadores)
  local fica = {}
  for j = 1, ncol do
    local usa = pandoc.utils.stringify(cab[j]):gsub(MARCA, ''):match('%S') ~= nil
    for _, l in ipairs(corpo) do if pandoc.utils.stringify(l[j]):gsub(MARCA, ''):match('%S') then usa = true end end
    if usa then fica[#fica + 1] = j end
  end
  local h, c2, al, w = {}, {}, {}, {}
  for k, j in ipairs(fica) do h[k] = pandoc.Blocks{pandoc.Plain(cab[j])}; al[k] = 'AlignDefault'; w[k] = 0 end
  for i, l in ipairs(corpo) do c2[i] = {}; for k, j in ipairs(fica) do c2[i][k] = l[j] end end
  if #fica == 0 then return antes end
  antes:insert(pandoc.utils.from_simple_table(pandoc.SimpleTable({}, al, w, h, c2)))
  return antes
end
