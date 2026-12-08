/** Web entry point for the Python Journey Apps Script deployment. */
function doGet(event) {
  const page = String(event && event.parameter && event.parameter.page || '');
  const pageFiles = {
    week02: 'Week02',
    week03: 'Week03',
    week04: 'Week04'
  };
  const fileName = pageFiles[page] || 'Index';
  const title = pageFiles[page]
    ? 'Python Journey · Tuần ' + page.slice(-2)
    : 'Python Journey · Học Python';

  return HtmlService.createTemplateFromFile(fileName)
    .evaluate()
    .setTitle(title)
    .setXFrameOptionsMode(HtmlService.XFrameOptionsMode.ALLOWALL);
}

/** Include an HTML fragment such as CourseStyles or CourseScripts. */
function include(fileName) {
  return HtmlService.createHtmlOutputFromFile(fileName).getContent();
}
