import '../jest/rnImport';
import React from 'react';
import Index from '../index.ios.js';
import { cardStyles } from '../components/HomeCard';

// Note: test renderer must be required after react-native.
import renderer from 'react-test-renderer';

function collectNodes(node, predicate, acc) {
  if (!node) {
    return acc;
  }
  if (predicate(node)) {
    acc.push(node);
  }
  const children = node.children || [];
  for (let i = 0; i < children.length; i++) {
    const child = children[i];
    if (typeof child === 'string') {
      if (predicate({ type: 'string', children: [child], props: {} })) {
        acc.push({ type: 'string', children: [child], props: {} });
      }
    } else {
      collectNodes(child, predicate, acc);
    }
  }
  return acc;
}

it('renders homepage correctly', () => {
  const tree = renderer.create(<Index />);
  expect(tree.toJSON()).toBeTruthy();
});

it('renders feature cards on the homepage', () => {
  const json = renderer.create(<Index />).toJSON();
  const cards = collectNodes(
    json,
    (node) =>
      node.props &&
      typeof node.props.testID === 'string' &&
      node.props.testID.indexOf('home-card-') === 0,
    []
  );
  expect(cards.length).toBe(4);
});

it('applies updated card styles', () => {
  expect(cardStyles.card.borderRadius).toBe(12);
  expect(cardStyles.card.backgroundColor).toBe('#FFFFFF');
  expect(cardStyles.card.shadowOpacity).toBe(0.12);
  expect(cardStyles.card.elevation).toBe(4);
  expect(cardStyles.cardTitle.fontSize).toBe(17);
});

it('renders homepage brand and card titles', () => {
  const json = renderer.create(<Index />).toJSON();
  const text = JSON.stringify(json);
  expect(text.indexOf('阿里云移动推送')).toBeGreaterThan(-1);
  expect(text.indexOf('消息推送')).toBeGreaterThan(-1);
  expect(text.indexOf('设备标识')).toBeGreaterThan(-1);
});
