figma.showUI(__html__, { width: 360, height: 540, themeColors: true });
figma.ui.onmessage = (message) => {
  if (message.type !== "insert" || typeof message.svg !== "string" ||
      typeof message.name !== "string" || !/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(message.name) ||
      !["line","filled"].includes(message.style) || message.svg.length > 100000) return;
  // Local bundled assets only. Reject markup capable of external loads or scripting.
  if (/<(?:script|foreignObject|image|use|a)\b|<!|<\?|\bon\w+\s*=|(?:href|style)\s*=|url\s*\(/i.test(message.svg)) {
    figma.notify("Invalid icon"); return;
  }
  try {
    const node = figma.createNodeFromSvg(message.svg.replace(/currentColor/g,"#111111"));
    node.name = "jhuicon / " + message.name + " / " + message.style;
    const center = figma.viewport.center;
    node.x = center.x - node.width / 2;
    node.y = center.y - node.height / 2;
    figma.currentPage.selection = [node];
    figma.viewport.scrollAndZoomIntoView([node]);
    figma.notify("Inserted " + message.name);
  } catch (error) { figma.notify("Unable to insert icon"); }
};
