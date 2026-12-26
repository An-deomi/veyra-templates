vim.opt.background = "{{mode}}"
vim.g.qs_colors = {
  bg = "{{bg}}",
  bgSecondary = "{{bgSecondary}}",
  bgTertiary = "{{bgTertiary}}",
  bgAccent = "{{bgAccent}}",
  bgAccentComplementary = "{{bgAccentComplementary}}",
  overlayBase = "{{overlayBase}}",
  fg = "{{fg}}",
  muted = "{{muted}}",
  border = "{{border}}",
  accent = "{{accent}}",
  accentComplementary = "{{accentComplementary}}",
  surface = "{{bgSecondary}}",
  bg_alt = "{{bgTertiary}}",
  selection = "{{bgAccent}}",
  float_border = "{{border}}",
  comment = "{{muted}}",
  func = "{{accent}}",
  keyword = "{{accentComplementary}}",
  type = "{{accentComplementary}}",
}
for k in pairs(package.loaded) do if k == "luna" or k:match("^luna%.") then package.loaded[k] = nil end end
pcall(vim.cmd.colorscheme, "luna")
