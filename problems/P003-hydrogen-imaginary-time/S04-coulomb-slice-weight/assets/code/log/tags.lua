-- tags.lua -- provenance tags in final.md are plain brackets: [D], [S], [V], [R], [A], [A1]..., [N], [?].
-- A tag that opens a sentence (first in its paragraph or list item, or after a full stop, or
-- right after a script name in code) is a claim tag: it becomes the margin-note macro of the
-- house template. A tag inside running text ("Under [A1] the integrand ...", "which [A2]
-- excludes") is a reference to an assumption; it stays in the sentence as inline \tagin{...},
-- because a margin note would remove a word from the sentence. Inside headings and tables
-- every tag is inline (a margin note in a heading or a longtable cell is fragile).
-- Nothing else is touched.
local function split(s)
  local t, rest = s:match("^%[([DSVRAN%?]%d*)%](.*)$")
  if t and (rest == "" or rest:match("^[%.,;:%)]+$")) then return t, rest end
  return nil
end
local macros = { D = "\\Dtag{}", R = "\\Rtag{}", N = "\\Ntag{}", ["?"] = "\\Qtag{}",
                 S = "\\Stag{}", V = "\\Vtag{}", A = "\\Atag{}" }

local function inline_all(inls)
  local out = pandoc.Inlines{}
  for _, el in ipairs(inls) do
    local t, rest = nil, nil
    if el.t == "Str" then t, rest = split(el.text) end
    if t then
      out:insert(pandoc.RawInline("latex", "\\tagin{" .. t .. "}"))
      if rest ~= "" then out:insert(pandoc.Str(rest)) end
    else out:insert(el) end
  end
  return out
end

local function claimish(prev)
  if prev == nil then return true end
  if prev.t == "Code" then return true end
  if prev.t == "Str" and prev.text:match("[%.:]$") then return true end
  return false
end

local function mixed(inls)
  local out = pandoc.Inlines{}
  local prev = nil
  for _, el in ipairs(inls) do
    local t, rest = nil, nil
    if el.t == "Str" then t, rest = split(el.text) end
    if t then
      if claimish(prev) then
        out:insert(pandoc.RawInline("latex", macros[t] or ("\\tagmark{[" .. t .. "]}")))
      else
        out:insert(pandoc.RawInline("latex", "\\tagin{" .. t .. "}"))
      end
      if rest ~= "" then out:insert(pandoc.Str(rest)) end
    else out:insert(el) end
    if el.t ~= "Space" and el.t ~= "SoftBreak" then prev = el end
  end
  return out
end

local pass1 = {
  Header = function(h) h.content = inline_all(h.content); return h end,
  Table = function(tb) return tb:walk({ Inlines = inline_all }) end,
}
local pass2 = { Inlines = mixed }
return { pass1, pass2 }
