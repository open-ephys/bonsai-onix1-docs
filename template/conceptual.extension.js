// Licensed to the .NET Foundation under one or more agreements.
// The .NET Foundation licenses this file to you under the MIT license.

/**
 * This method will be called at the start of exports.transform in conceptual.html.primary.js
 */
exports.preTransform = function (model) {
  var hardwareDirectory = model._key.split("/")[2];
  model.oe =
    {
      "path": model._key.split(".").slice(null,-1).join().split("/").slice(1).join("/"),
      "hardwareDirectory": hardwareDirectory,
      "workflowHref": "~/articles/hardware/" + hardwareDirectory + "/workflow.html",
      "separateBreakoutBoard": model.operator !== "ConfigureBreakoutBoard"
    };
  return model;
}

/**
 * This method will be called at the end of exports.transform in conceptual.html.primary.js
 */
exports.postTransform = function (model) {
  checkFigures(model);
  return model;
}

/**
 * Every image and video must be in a figure with a caption. Exempt are workflows, which carry their own copy
 * button, the landing page's image, and images that are part of something else: in a table cell, in a link, or
 * in a line of text.
 */
function checkFigures(model) {
  var html = model.conceptual || "";
  var voids = { img: 1, br: 1, hr: 1, source: 1, input: 1, wbr: 1, col: 1, area: 1, embed: 1, track: 1 };
  var tag = /<!--[\s\S]*?-->|<(\/?)([a-zA-Z][\w-]*)([^>]*)>/g;
  var stack = [];
  var problems = [];
  var match;
  while ((match = tag.exec(html)) !== null) {
    var name = (match[2] || "").toLowerCase();
    if (!name) continue;
    if (match[1]) {
      if (!stack.some(function (open) { return open.name === name; })) continue;
      while (stack[stack.length - 1].name !== name) stack.pop();
      var element = stack.pop();
      if (element && name === "figure") {
        var caption = /<figcaption[^>]*>([\s\S]*?)<\/figcaption>/i.exec(html.slice(element.start, tag.lastIndex));
        if (!caption || !caption[1].replace(/<[^>]*>/g, "").trim())
          problems.push("figure " + source(html.slice(element.start)) + " has no caption");
      }
      continue;
    }

    if ((name === "img" || name === "video") && !exempt(stack, html, match.index, name))
      problems.push(name.replace("img", "image") + " " + source(html.slice(match.index)) + " has no figure caption");
    if (!voids[name] && !/\/$/.test(match[3]))
      stack.push({ name: name, attributes: match[3], start: match.index });
  }

  problems.forEach(function (problem) {
    console.error(problem);
  });
}

function exempt(stack, html, index, name) {
  for (var i = 0; i < stack.length; i++) {
    var element = stack[i];
    if (/^(figure|td|th|a)$/.test(element.name)) return true;
    if (element.name === "div" && /class="[^"]*\b(workflow|landing)\b/.test(element.attributes)) return true;
  }
  if (name !== "img") return false;

  // NB: Markdig writes each block on a line of its own, so an image with text on its line sits in a sentence.
  var start = html.lastIndexOf("\n", index) + 1;
  var end = html.indexOf("\n", index);
  var line = html.slice(start, end < 0 ? html.length : end);
  return /\S/.test(line.replace(/<[^>]*>/g, ""));
}

// NB: a video names its file on a <source> inside it, so this reads the first src from where the element starts.
function source(html) {
  var src = /src="([^"]*)"/i.exec(html);
  return src ? src[1].replace(/^~\//, "") : "(no source)";
}
