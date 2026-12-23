'use strict';

/**
 * iOS 27 Liquid Glass Theme Extension (`theme-ios27-glass.community`)
 * Contributes Light and Dark optical Liquid Glass themes via manifest.json.
 */
function activate(context) {
  if (context && context.logger && typeof context.logger.info === 'function') {
    context.logger.info('iOS 27 Liquid Glass theme extension activated.');
  }
}

function deactivate() {
  // Themes are automatically unregistered by the obox host on deactivation.
}

module.exports = { activate, deactivate };
