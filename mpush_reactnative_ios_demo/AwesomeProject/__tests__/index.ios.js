import 'react-native';
import React from 'react';
import Index from '../index.ios.js';
import HomeCard, { cardStyles } from '../components/HomeCard';

// Note: test renderer must be required after react-native.
import renderer from 'react-test-renderer';

it('renders homepage correctly', () => {
  const tree = renderer.create(<Index />);
  expect(tree).toBeTruthy();
});

it('renders feature cards on the homepage', () => {
  const tree = renderer.create(<Index />);
  const cards = tree.root.findAll(
    (node) =>
      node.props &&
      typeof node.props.testID === 'string' &&
      node.props.testID.indexOf('home-card-') === 0
  );
  expect(cards.length).toBe(4);
});

it('applies updated card styles', () => {
  expect(cardStyles.card.borderRadius).toBe(12);
  expect(cardStyles.card.backgroundColor).toBe('#FFFFFF');
  expect(cardStyles.card.shadowOpacity).toBe(0.12);
  expect(cardStyles.card.elevation).toBe(4);
  expect(cardStyles.cardTitle.fontSize).toBe(17);
  expect(cardStyles.cardTitle.color).toBe('#102A43');
  expect(cardStyles.cardDescription.color).toBe('#486581');
  expect(cardStyles.accentBar.height).toBe(4);
});

it('renders a HomeCard with title and description', () => {
  const tree = renderer.create(
    <HomeCard
      title="消息推送"
      description="测试描述"
      accentColor="#FF6A00"
      testID="home-card-push-message"
    />
  );
  const titleNode = tree.root.find(
    (node) => node.children && node.children.indexOf('消息推送') >= 0
  );
  expect(titleNode).toBeTruthy();
});
