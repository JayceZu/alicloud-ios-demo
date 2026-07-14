//
//  HelloWorldViewController.m
//  hello_world_ios_demo
//

#import "HelloWorldViewController.h"

@interface HelloWorldViewController ()

@property (nonatomic, strong) UILabel *greetingLabel;
@property (nonatomic, strong) UIButton *toggleButton;
@property (nonatomic, assign) BOOL showingChinese;

@end

@implementation HelloWorldViewController

- (void)viewDidLoad {
    [super viewDidLoad];

    self.view.backgroundColor = [UIColor colorWithRed:0.95 green:0.97 blue:1.0 alpha:1.0];
    self.showingChinese = NO;

    self.greetingLabel = [[UILabel alloc] init];
    self.greetingLabel.text = @"Hello, World!";
    self.greetingLabel.font = [UIFont systemFontOfSize:32 weight:UIFontWeightSemibold];
    self.greetingLabel.textColor = [UIColor colorWithRed:0.12 green:0.22 blue:0.40 alpha:1.0];
    self.greetingLabel.textAlignment = NSTextAlignmentCenter;
    self.greetingLabel.translatesAutoresizingMaskIntoConstraints = NO;
    [self.view addSubview:self.greetingLabel];

    self.toggleButton = [UIButton buttonWithType:UIButtonTypeSystem];
    [self.toggleButton setTitle:@"切换问候语" forState:UIControlStateNormal];
    self.toggleButton.titleLabel.font = [UIFont systemFontOfSize:18 weight:UIFontWeightMedium];
    self.toggleButton.translatesAutoresizingMaskIntoConstraints = NO;
    [self.toggleButton addTarget:self
                          action:@selector(toggleGreeting)
                forControlEvents:UIControlEventTouchUpInside];
    [self.view addSubview:self.toggleButton];

    [NSLayoutConstraint activateConstraints:@[
        [self.greetingLabel.centerXAnchor constraintEqualToAnchor:self.view.centerXAnchor],
        [self.greetingLabel.centerYAnchor constraintEqualToAnchor:self.view.centerYAnchor constant:-24],
        [self.greetingLabel.leadingAnchor constraintGreaterThanOrEqualToAnchor:self.view.leadingAnchor constant:24],
        [self.greetingLabel.trailingAnchor constraintLessThanOrEqualToAnchor:self.view.trailingAnchor constant:-24],

        [self.toggleButton.centerXAnchor constraintEqualToAnchor:self.view.centerXAnchor],
        [self.toggleButton.topAnchor constraintEqualToAnchor:self.greetingLabel.bottomAnchor constant:28],
    ]];
}

- (void)toggleGreeting {
    self.showingChinese = !self.showingChinese;
    self.greetingLabel.text = self.showingChinese ? @"你好，世界！" : @"Hello, World!";
}

@end
