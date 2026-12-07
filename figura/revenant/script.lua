-- =====================================================================
--  Revenant · avatar Figura « armure creuse »
--  Idée : le corps du Revenant, c'est son armure. Là où il n'y a pas de
--  pièce de métal, il n'y a RIEN. Sans aucune pièce, l'âme est visible
--  (translucide, géré par le datapack : pouvoir apoli:model_color).
--  Ce script ne lit que l'équipement : il marche même sans le datapack.
-- =====================================================================

-- Les matériaux qui « retiennent une âme » (même liste que le tag #rvn:vessel).
local METALS = { "chainmail", "iron", "golden", "diamond", "netherite" }

-- Vrai si l'objet est une pièce d'armure en métal.
local function isMetal(item)
  if item == nil or item:isEmpty() then return false end
  local id = item.id
  for _, m in ipairs(METALS) do
    if id:find("minecraft:" .. m .. "_", 1, true) then return true end
  end
  return false
end

-- Emplacements Figura : 3 = pieds, 4 = jambes, 5 = torse, 6 = tête.
local function wearing()
  return {
    feet  = isMetal(player:getItem(3)),
    legs  = isMetal(player:getItem(4)),
    chest = isMetal(player:getItem(5)),
    head  = isMetal(player:getItem(6)),
  }
end

local V = vanilla_model
local last = ""

-- Montre ou cache chaque morceau du joueur (jamais l'armure : V.ARMOR reste visible).
local function apply(w)
  local any = w.feet or w.legs or w.chest or w.head
  -- Ombre (aucune pièce) : on montre tout, le datapack la rend translucide.
  local show = function(covered) return (not any) or covered end
  V.HEAD:setVisible(show(w.head));        V.HAT:setVisible(show(w.head))
  V.BODY:setVisible(show(w.chest));       V.JACKET:setVisible(show(w.chest))
  V.LEFT_ARM:setVisible(show(w.chest));   V.LEFT_SLEEVE:setVisible(show(w.chest))
  V.RIGHT_ARM:setVisible(show(w.chest));  V.RIGHT_SLEEVE:setVisible(show(w.chest))
  V.LEFT_LEG:setVisible(show(w.legs));    V.LEFT_PANTS:setVisible(show(w.legs))
  V.RIGHT_LEG:setVisible(show(w.legs));   V.RIGHT_PANTS:setVisible(show(w.legs))
end

local t = 0
function events.tick()
  local w = wearing()
  -- On ne réapplique la visibilité que si l'équipement a changé (économe).
  local key = tostring(w.feet) .. tostring(w.legs) .. tostring(w.chest) .. tostring(w.head)
  if key ~= last then apply(w); last = key end

  t = t + 1
  local pos = player:getPos()
  -- Yeux de feu d'âme dans le heaume, toutes les 6 ticks.
  if w.head and t % 6 == 0 then
    local eye = pos + vec(0, player:getEyeHeight(), 0) + player:getLookDir() * 0.25
    particles:newParticle("minecraft:soul_fire_flame", eye, vec(0, 0.005, 0)):setScale(0.35)
  end
  -- Brume de cendres aux pieds quand l'armure est incomplète (l'âme « fuit »).
  if not (w.feet and w.legs and w.chest and w.head) and t % 4 == 0 then
    local r = vec(math.random() - 0.5, 0.1, math.random() - 0.5) * 0.6
    particles:newParticle("minecraft:soul", pos + r, vec(0, 0.02, 0)):setScale(0.5)
  end
end
