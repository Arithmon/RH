-- SPDX-License-Identifier: MIT
-- Permit wrapping hexadecimal fingerprints without adding visible delimiters.
function Code(el)
  if #el.text < 40 or not el.text:match("^[0-9a-f]+$") then
    return nil
  end
  local groups = {}
  for first = 1, #el.text, 12 do
    groups[#groups + 1] = el.text:sub(first, first + 11)
  end
  return pandoc.RawInline("latex", "\\texttt{" .. table.concat(groups, "\\allowbreak{}") .. "}")
end

function CodeBlock(el)
  if el.classes:includes("sh") and el.text:match("^python3 %-B tools/verify_p2%.py ") then
    el.text = el.text:gsub(" %-%-packages ", " \\" .. "\n  --packages ")
    return el
  end
end
