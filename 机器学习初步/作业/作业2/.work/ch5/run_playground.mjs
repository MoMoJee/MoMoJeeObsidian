import fs from 'node:fs/promises';
import path from 'node:path';
import {createRequire} from 'node:module';
const require = createRequire(import.meta.url);
const {chromium} = require(path.join(process.env.PLAYGROUND_PW, 'node_modules', 'playwright'));
const browser = await chromium.launch({headless:true,executablePath:process.env.PLAYGROUND_CHROME});
const candidates = [
  {name:'noise4', activation:'tanh', shape:'4', lr:0.03, noise:45, percent:10, shot:true},
  {name:'noise6', activation:'tanh', shape:'6', lr:0.03, noise:45, percent:10},
  {name:'gaussian', activation:'linear', shape:'2', lr:0.03, dataset:'gauss', shot:true},
  {name:'linear2', activation:'linear', shape:'2', lr:0.03, shot:true},
  {name:'linear8', activation:'linear', shape:'8', lr:0.03, shot:true},
  {name:'tanh', activation:'tanh', shape:'8', lr:0.03, shot:true},
  {name:'relu', activation:'relu', shape:'8', lr:0.03, shot:true},
  {name:'sigmoid', activation:'sigmoid', shape:'8', lr:0.03, shot:true},
  {name:'slow', activation:'tanh', shape:'8', lr:0.0001, shot:true},
  {name:'fast', activation:'tanh', shape:'8', lr:3, shot:true},
  {name:'fast10', activation:'tanh', shape:'8', lr:10},
  {name:'noise_small', activation:'tanh', shape:'2', lr:0.03, noise:45, percent:10, shot:true},
  {name:'noise_large', activation:'tanh', shape:'8,8', lr:0.03, noise:45, percent:10, shot:true},
  {name:'noise_mid', activation:'tanh', shape:'8', lr:0.03, noise:45, percent:10, shot:true},
];
const cases = candidates.filter(c => process.argv.length === 2 || process.argv.slice(2).includes(c.name));
async function run(config) {
  const context = await browser.newContext({viewport:{width:1280,height:1130},deviceScaleFactor:2});
  try {
    const page = await context.newPage();
    const url = 'https://playground.tensorflow.org/#' + new URLSearchParams({
      activation:config.activation, batchSize:'10', dataset:config.dataset ?? 'xor', regDataset:'reg-plane',
      learningRate:String(config.lr), regularizationRate:'0', noise:String(config.noise ?? 0),
      networkShape:config.shape, seed:'0.38301', showTestData:'true', discretize:'false',
      percTrainData:String(config.percent ?? 50), x:'true', y:'true', xTimesY:'false',
      xSquared:'false', ySquared:'false', cosX:'false', sinX:'false', cosY:'false', sinY:'false',
      collectStats:'false', problem:'classification', initZero:'false', hideText:'false'
    });
    await page.goto(url,{waitUntil:'domcontentloaded',timeout:30000});
    await page.locator('#iter-number').filter({hasText:'000,000'}).waitFor({timeout:30000});
    const checkpoints = config.noise ? [0,10,50,100,200,300,600] : [0,10,50,100,200,280,290,300];
    const data = await page.evaluate(epochs => {
      const step = document.querySelector('#next-step-button');
      const values = [];
      let previous = 0;
      for (const target of epochs) {
        for (let i = previous; i < target; i++) step.click();
        values.push({epoch:Number(document.querySelector('#iter-number').textContent.replace(/,/g,'')),
          train:Number(document.querySelector('#loss-train').textContent), test:Number(document.querySelector('#loss-test').textContent)});
        previous = target;
      }
      return values;
    }, checkpoints);
    if (data.some(({epoch},i)=>epoch!==checkpoints[i])) throw new Error('Incorrect epoch number');
    if (config.shot) {
      const outputFolder = path.resolve('../../figures');
      if (config.name==='tanh') {
                const clip = await page.evaluate(() => {
          const controls = document.querySelector('#top-controls').getBoundingClientRect();
          const main = document.querySelector('#main-part').getBoundingClientRect();
          const y = Math.floor(controls.top);
          return {x: Math.floor(main.x)-4, y, width: Math.ceil(main.width)+8,
            height: Math.ceil(main.bottom)-y+4};
        });
        await page.screenshot({path:path.join(outputFolder,'ch5_playground.png'),clip});
      }
      await page.locator('.column.output').screenshot({path:path.join(outputFolder,`ch5_${config.name}.png`)});
    }
    await fs.writeFile(config.name+'.json',JSON.stringify({config,url,data},null,2));
    console.log(config.name, JSON.stringify(data));
  } finally { await context.close(); }
}
try {
  for (let i=0; i<cases.length; i+=3) await Promise.all(cases.slice(i,i+3).map(run));
} finally { await browser.close(); }



